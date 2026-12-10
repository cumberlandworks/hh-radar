#!/usr/bin/env python3
"""fix39: the executor's fixes on research/geocoded-rutherford.json after geocode_v2zone.py (idempotent; re-run after a
fresh geocode). Order: combine_rutherford.py -> geocode_v2zone.py -> this -> apply_google_hours.py -> merge_v2zone.py.
  - PTS: Toot's Smyrna, "301 Sam Ridley Pkwy W, Smyrna" had no hit (spelled out too). "301 Sam Ridley Parkway, Smyrna"
    (the W dropped) gives three house hits on the parkway. The one taken is ~80 m from the pin of the map link on
    toots.com's own Smyrna block (maps.app.goo.gl/R13JzyK8nuiQxz9v7 -> "301 Sam Ridley Pkwy W" at 35.9870132,
    -86.5459253) and ~400 m east of 430 Sam Ridley Pkwy W (Buffalo Wild Wings Smyrna), as the numbering runs. The other
    two hits (2 km and 4.5 km east) were not used. Never guessed.
  - CLOSED: venues the closure check (BRIEF-closure-check.md + the Chrome banner) found closed or moved, under the
    closure rule (TJ, 2026-11-04): a dated closure source, or Google "Permanently closed" / "Relocated".
  - NOT_CLOSED: the not-added leads the researchers called "closed / moved", re-checked (web + Google banner).
"""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..')
REPO_TOOLS = os.path.join(R, '..', '..', 'refresh-20261102')
p = os.path.join(R, 'geocoded-rutherford.json'); d = json.load(open(p))
CLOSED = {}
NOT_CLOSED = {}
exec(open(os.path.join(H, 'closure_calls.py')).read()) if os.path.exists(os.path.join(H, 'closure_calls.py')) else None
keep = []
for v in d['added']:
    if v['name'] in CLOSED:
        u, why = CLOSED[v['name']]
        d['not_added'].append({'lead': v['lead'], 'reason': 'closed / moved', 'url': u, 'detail': 'fix39 closure check: ' + why})
    else:
        keep.append(v)
d['added'] = keep
for n in d['not_added']:
    if n['lead'] in NOT_CLOSED:
        reason, url, why = NOT_CLOSED[n['lead']]
        n.update({'reason': reason, 'url': url, 'detail': 'fix39 closure check: ' + why})
PTS = {"Toot's Smyrna": (35.9877130, -86.5460730,
        '301 Sam Ridley Parkway, Smyrna ("301 Sam Ridley Pkwy W, Smyrna" had no hit; of three house hits, the one ~80 m from '
        "toots.com's own map pin)",
        "301, Sam Ridley Parkway, Loafer's Corner, Smyrna, Rutherford County, Middle Tennessee, Tennessee, 37167, United States")}
for v in d['added']:
    if v['name'] in PTS and not isinstance(v.get('lat'), (int, float)):
        la, lo, q, dn = PTS[v['name']]
        pt = json.loads(subprocess.run(['node', os.path.join(REPO_TOOLS, 'v2zone_helper.js'), 'place'], capture_output=True, text=True,
            input=json.dumps({'items': [{'lat': la, 'lon': lo, 'addr_hood_text': None, 'text_hood': v.get('neighborhood')}]})).stdout)[0]
        v['lat'], v['lon'] = la, lo
        v['geocode'] = {'query': q, 'display_name': dn, 'osm_hood': None, 'point_hood': pt['point_hood'],
                        'addr_hood': pt['addr_hood'], 'match': 'house hit, W dropped (point checked against the site map pin)',
                        'by': 'executor fix39 retry'}
        print('%s -> %s (%s); text hood %s (%s)' % (v['name'], pt['point_hood'], pt['point_zone'], pt['addr_hood'], pt['addr_zone']))
# HOOD: the address's town decides the hood (fix38's rezone order, tested by "every venue sits in the hood its address
# gives"). Cinco De Mayo's point (820 Expo Dr, Smyrna) is nearest the La Vergne centroid; its address is Smyrna.
for v in d['added']:
    if v['name'] == 'Cinco De Mayo Mexican Restaurant (Smyrna)':
        v['hood'] = 'Smyrna'
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print('added %d, not added %d' % (len(d['added']), len(d['not_added'])))
