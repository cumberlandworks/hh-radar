#!/usr/bin/env python3
"""fix40: combine the four S1 batches into research/research-<zone>.json for wilson, sumner and southeast, with the
executor's fixes.

Generic (as fix31-39): HTML entities in names and deals, corroborated only with 2+ sources, empty notes dropped,
24:00+ normalized to 00:00/01:00/02:00 (midnight is 00:00), a not_added `note` moved to `detail`, `hours_note` ->
`hours_notes`. Each batch holds one zone (batch-plan.json, from make_batches_fix40.py). Then the executor's own fixes per
zone run from fixes_<zone>.py (exec'd here with `out`, `by`, `na`, `src`, `drop`, `undrop`, `D`, `WEEK` in scope): every
hand-off opened on the Mac (files in research/<zone>/pdf/, thread folder only) or in TJ's Chrome.
Order: make_batches_fix40.py -> (S1) -> this -> geocode_v2zone.py (each zone) -> finish_fix40.py -> apply_google_hours.py
-> merge_v2zone.py --out ../refresh-20261205/venues-20261210-<NN>-<zone>.json, in the order wilson, sumner, southeast.
"""
import html, json, os
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, '..')
D = '2026-12-10'
WEEK = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
FIX = {'24:00': '00:00', '25:00': '01:00', '26:00': '02:00'}
plan = json.load(open(os.path.join(H, 'batch-plan.json')))


def src(url, kind='venue', confirmed=None):
    return {'url': url, 'kind': kind, 'seen': D, 'confirmed': confirmed}


for zone in ['wilson', 'sumner', 'southeast']:
    out = {'added': [], 'not_added': []}
    log = []
    for b in [p for p in plan if p['zone'] == zone]:
        o = json.load(open(os.path.join(R, zone, 'batch%d-out.json' % b['batch'])))
        out['added'] += o.get('added', []); out['not_added'] += o.get('not_added', [])
    for v in out['added']:
        for k in ('lead', 'name', 'address'):
            v[k] = html.unescape(v[k])
        if 'hours_note' in v:
            v['hours_notes'] = v.pop('hours_note')
        for d, rs in (v.get('hours') or {}).items():
            for r in rs:
                for j in (0, 1):
                    if r[j] in FIX:
                        log.append('%s hours %s %s -> %s' % (v['name'], d, r[j], FIX[r[j]])); r[j] = FIX[r[j]]
        for w in v['windows']:
            for k in ('start', 'end'):
                if w.get(k) in FIX:
                    log.append('%s window %s %s -> %s' % (v['name'], k, w[k], FIX[w[k]])); w[k] = FIX[w[k]]
            for dl in w['deals']:
                dl['desc'] = html.unescape(dl['desc'])
            w['research_notes'] = html.unescape(w.get('research_notes') or '') or None
            if w.get('corroborated') and len(w['sources']) < 2:
                w['corroborated'] = False; log.append('%s: corroborated false (one source)' % v['name'])
            if not w.get('notes'):
                w.pop('notes', None)
            if not w.get('research_notes'):
                w.pop('research_notes', None)
    for n in out['not_added']:
        n['lead'] = html.unescape(n['lead'])
        if n.get('note'):
            n['detail'] = n.pop('note')
    by = {v['lead']: v for v in out['added']}
    na = {n['lead']: n for n in out['not_added']}

    def drop(lead, reason, url, detail):
        v = by.pop(lead)
        out['added'].remove(v)
        out['not_added'].append({'lead': lead, 'reason': reason, 'url': url, 'detail': detail})
        na[lead] = out['not_added'][-1]

    def undrop(lead, rec):
        out['not_added'].remove(na.pop(lead))
        rec['lead'] = lead
        out['added'].append(rec); by[lead] = rec

    exec(open(os.path.join(H, 'fixes_common.py')).read())
    fx = os.path.join(H, 'fixes_%s.py' % zone)
    if os.path.exists(fx):
        exec(open(fx).read())
    # Chrome page reads (chrome-pages.json): pages that block the fetch tools and curl, applied once read.
    cp = os.path.join(H, 'chrome-pages.json')
    if os.path.exists(cp):
        exec(open(os.path.join(H, 'apply_chrome_pages.py')).read())
    json.dump(out, open(os.path.join(R, 'research-%s.json' % zone), 'w'), indent=1, ensure_ascii=False)
    print('%s: added %d, not added %d' % (zone, len(out['added']), len(out['not_added'])))
    print('  added: ' + '; '.join(v['name'] for v in out['added']))
    for l in log:
        print('  ', l)
