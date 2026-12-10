#!/usr/bin/env python3
"""fix40 addendum (v2.12.1, TJ 2026-12-10: "Yes, add them"): Jonathan's Grille Smyrna and Murfreesboro, in the
Murfreesboro & Smyrna (rutherford) zone that fix39 ran. The chain's locations page (curl, 2026-12-10; saved as
pdf/jonathansgrille-locations-b.html, thread only) lists "SMYRNA 160 W Sam Ridley Parkway, Smyrna, TN" and
"MURFREESBORO 2911 Medical Center Pkwy, Murfreesboro, TN", with no ZIPs; its one daily-specials page covers every
Tennessee location (text unchanged since the morning's read). fix39's discovery set Jonathan's aside as "other town"
(it saw the Mt. Juliet and Gallatin ones). Same builder as fix40's three locations (fixes_common.jonathans), so all
five new Jonathan's carry the same windows.
ZIPs: from each Google listing (the S2 Chrome read, addendum-rutherford/hours-google.json), checked against Nominatim's
postcode in the geocode step.
Writes research/research-rutherford-b.json (BRIEF-v2zone shape). Order: this -> geocode_v2zone.py ->
finish_fix40.py rutherford research/geocoded-rutherford-b.json -> merge_v2zone.py --addendum --suffix b.
"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, '..'); R = os.path.join(F, '..')
D = '2026-12-10'
WEEK = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']


def src(url, kind='venue', confirmed=None):
    return {'url': url, 'kind': kind, 'seen': D, 'confirmed': confirmed}


exec(open(os.path.join(F, 'fixes_common.py')).read())
ZIP = json.load(open(os.path.join(H, 'zips.json')))
out = {'added': [], 'not_added': []}
for name, addr, city in [("Jonathan's Grille Smyrna", '160 W Sam Ridley Parkway', 'Smyrna'),
                         ("Jonathan's Grille Murfreesboro", '2911 Medical Center Pkwy', 'Murfreesboro')]:
    rec = jonathans(name, addr, city, ZIP[name], '%s at %s (no ZIP; %s from its Google listing)' % (city, addr, ZIP[name]))
    rec['lead'] = '%s (executor addendum, from jonathansgrille.com)' % name
    out['added'].append(rec)
json.dump(out, open(os.path.join(R, 'research-rutherford-b.json'), 'w'), indent=1, ensure_ascii=False)
print('added %d: %s' % (len(out['added']), '; '.join('%s %s' % (v['name'], v['zip']) for v in out['added'])))
