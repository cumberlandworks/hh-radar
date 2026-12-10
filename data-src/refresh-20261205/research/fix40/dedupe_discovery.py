#!/usr/bin/env python3
"""fix40: the executor's dedupe of each zone's discovery leads (leads/discovery-<zone>.json `leads`) against every
town lead file (leads-<zone>.json, all four) and every venue in venues.json (same normalized name in the same town, or
the same street number and street with a similar name), plus the executor's own rejections (REJECT: another state's
town, etc.). Writes `accepted` and `executor_dedupe` into each discovery file (rerunnable: it reads `leads` only).
Usage: python3 dedupe_discovery.py <venues.json>
"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
L = os.path.join(H, '..', '..', 'leads')
V = json.load(open(sys.argv[1]))['venues']
ZONES = ['wilson', 'sumner', 'southeast']
# The executor's rejections after reading each lead's evidence (name -> why).
REJECT = {
    'wilson': {
        '7th Street Bar & Grill': 'another state: the page is visitlebanonvalley.com (Lebanon County, Pennsylvania)',
    },
    'sumner': {},
    'southeast': {},
}


def norm(s):
    s = (s or '').lower().replace('&amp;', '&').replace('’', "'")
    s = re.sub(r'\(.*?\)', ' ', s)
    s = re.sub(r"[^a-z0-9 ]", ' ', s.replace("'", ''))
    s = re.sub(r'\b(the|and|bar|grill|grille|restaurant|pub|kitchen|tavern|eatery|co|company|nashville|tn)\b', ' ', s)
    return ' '.join(s.split())


def street(a):
    m = re.match(r'\s*(\d+)\s+([A-Za-z0-9. ]+?)(?:,|$)', a or '')
    return (m.group(1), norm(m.group(2)).split(' ')[0]) if m else None


known = []
for z in ['rutherford'] + ZONES:
    for l in json.load(open(os.path.join(L, 'leads-%s.json' % z))):
        known.append(('lead file ' + z, l['name'], l.get('hood_guess'), l.get('address')))
for v in V:
    known.append(('venues.json ' + v['id'], v['name'], v.get('hood'), v.get('address')))
for z in ZONES:
    p = os.path.join(L, 'discovery-%s.json' % z)
    if not os.path.exists(p):
        print(z, 'no discovery file yet'); continue
    d = json.load(open(p))
    acc, log = [], []
    for l in d['leads']:
        l = dict(l, name=l['name'].replace('&amp;', '&'))
        n, t, s = norm(l['name']), l['town'], street(l.get('address'))
        hit = None
        for src, kn, kt, ka in known:
            same_name = n and norm(kn) == n and (kt or '') == t
            ks = street(ka)
            same_street = s and ks and s == ks and (norm(kn).split(' ')[:1] == n.split(' ')[:1])
            if same_name or same_street:
                hit = '%s (%s)' % (src, kn); break
        if not hit:
            for a in acc:
                if norm(a['name']) == n and a['town'] == t:
                    hit = 'repeat within discovery'; break
        if hit:
            log.append('%s: duplicate of %s' % (l['name'], hit))
        elif l['name'] in REJECT[z]:
            log.append('%s: rejected, %s' % (l['name'], REJECT[z][l['name']]))
        else:
            acc.append(l)
    d['accepted'] = acc
    d['executor_dedupe'] = ('fix40 executor (dedupe_discovery.py): %d leads checked against the four town lead files and every '
                            'venue in venues.json; %d accepted. ' % (len(d['leads']), len(acc))) + ' '.join(log)
    json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
    print('%s: %d leads -> %d accepted; %s' % (z, len(d['leads']), len(acc), '; '.join(log) or 'no rejections'))
