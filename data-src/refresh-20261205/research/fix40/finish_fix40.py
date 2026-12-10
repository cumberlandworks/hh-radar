#!/usr/bin/env python3
"""fix40: the executor's fixes on research/geocoded-<zone>.json after geocode_v2zone.py (idempotent; re-run after a
fresh geocode). Order: combine_fix40.py -> geocode_v2zone.py (each zone) -> this -> apply_google_hours.py -> merge.
Usage: python3 finish_fix40.py <zone> [<geocoded JSON>]
  - HOOD: every add's `hood` is the town its own address names (hood_zone.js townHoodFor: the city line, else a
    town-zone ZIP such as 37214 for Donelson & Opry Mills), else its researched neighborhood text. fix38's re-zone rule
    (tested: "every venue sits in the hood its address gives") puts the address's town first; the merge would otherwise
    take the point's nearest centroid (fix39's Cinco De Mayo case), so this sets it for every add, not one by one.
  - PTS: hand-set points, each from a Nominatim POI hit (or the venue's own map pin), never guessed; they replace a
    street-level hit (closure_calls_<zone>.py may list them; fix40: four Opry Mills venues).
  - CLOSED / NOT_CLOSED: the closure check's outcome (closure_calls_<zone>.py), under TJ's closure rule (2026-11-04):
    a dated closure source, or Google "Permanently closed" / "Relocated". "Temporarily closed" found while researching
    a new venue: not added (TEMP), and on the watchlist.
"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..')
REPO = os.path.expanduser('~/Documents/hh-radar')
zone = sys.argv[1]
# Optional second argument: another geocoded file for the zone (the v2.12.1 addendum's geocoded-rutherford-b.json).
p = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(R, 'geocoded-%s.json' % zone); d = json.load(open(p))
CLOSED, NOT_CLOSED, TEMP, PTS = {}, {}, {}, {}
cc = os.path.join(H, 'closure_calls_%s.py' % zone)
if os.path.exists(cc):
    exec(open(cc).read())
keep = []
for v in d['added']:
    if v['name'] in CLOSED:
        u, why = CLOSED[v['name']]
        d['not_added'].append({'lead': v['lead'], 'reason': 'closed / moved', 'url': u, 'detail': 'fix40 closure check: ' + why})
    elif v['name'] in TEMP:
        u, why = TEMP[v['name']]
        d['not_added'].append({'lead': v['lead'], 'reason': 'temporarily closed', 'url': u, 'detail': 'fix40 closure check: ' + why})
    else:
        keep.append(v)
d['added'] = keep
for n in d['not_added']:
    if n['lead'] in NOT_CLOSED:
        reason, url, why = NOT_CLOSED[n['lead']]
        n.update({'reason': reason, 'url': url, 'detail': 'fix40 closure check: ' + why})
for v in d['added']:
    if v['name'] in PTS:
        la, lo, q, match = PTS[v['name']]
        v['lat'], v['lon'] = la, lo
        v['geocode'] = dict(v.get('geocode') or {}, query=q, match=match, by='executor fix40')
        print('PTS %s -> %s, %s (%s)' % (v['name'], la, lo, match))
# HOOD from the address (townHoodFor), else the researched neighborhood text (hoodFromText).
js = ("const H=require(%r);const items=JSON.parse(require('fs').readFileSync(0,'utf8'));"
      "console.log(JSON.stringify(items.map(v=>H.townHoodFor(v)||H.hoodFromText(v.neighborhood)||null)))") % os.path.join(REPO, 'data-src', 'hood_zone.js')
hoods = json.loads(subprocess.run(['node', '-e', js], input=json.dumps([{'city': v.get('city'), 'zip': v.get('zip'),
    'neighborhood': v.get('neighborhood')} for v in d['added']]), capture_output=True, text=True, check=True).stdout)
for v, h in zip(d['added'], hoods):
    if h and v.get('hood') != h:
        v['hood'] = h
    if not h:
        print('NO HOOD from address or text: %s (%s, %s %s)' % (v['name'], v.get('address'), v.get('city'), v.get('zip')))
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print('%s: added %d, not added %d; hoods: %s' % (zone, len(d['added']), len(d['not_added']),
      ', '.join(sorted({'%s %d' % (h, hoods.count(h)) for h in hoods if h}))))
