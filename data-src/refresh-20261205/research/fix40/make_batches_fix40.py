#!/usr/bin/env python3
"""fix40: split the three town zones' leads into four S1 batches, split by zone (paste: "up to 4 Sonnet subagents for
all three, split by zone").

Reads leads/leads-<zone>.json (fix38 C2; not rebuilt) and leads/discovery-<zone>.json (`accepted`, fix40's discovery,
leads only, deduped by the executor against the lead files and every listed venue) for wilson, sumner and southeast.
Each batch holds ONE zone, so its researcher gets one zone paragraph of task-line-s1-fix40.md. The zone with the most
leads gets two batches (dealt round-robin after sorting by town then name); the other two get one each.
Writes research/<zone>/batch<N>-leads.json (N global 1..4) and prints the plan. Same lead shape as fix39's
make_batches.py; a repeated name inside a zone gets its town, so `lead` stays unique for the combine step.
"""
import collections, json, os
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, '..')
L = os.path.join(R, '..', 'leads')
ZONES = ['wilson', 'sumner', 'southeast']
rows = {}
for z in ZONES:
    leads = json.load(open(os.path.join(L, 'leads-%s.json' % z)))
    dp = os.path.join(L, 'discovery-%s.json' % z)
    disc = json.load(open(dp)).get('accepted', []) if os.path.exists(dp) else []
    rs = [{k: l.get(k) for k in ('hood_guess', 'zone', 'name', 'neighborhood_text', 'address', 'guides', 'site')} for l in leads]
    for l in disc:
        rs.append({'hood_guess': l['town'], 'zone': z, 'name': l['name'], 'neighborhood_text': l['town'],
                   'address': l.get('address'), 'guides': [{'url': l['url'], 'confirmed': None}], 'site': l.get('site')})
    dupe = {n for n, k in collections.Counter(r['name'] for r in rs).items() if k > 1}
    for r in rs:
        if r['name'] in dupe:
            r['name'] = '%s (%s)' % (r['name'], r['hood_guess'])
    assert len({r['name'] for r in rs}) == len(rs), z
    rs.sort(key=lambda r: (r['hood_guess'], r['name'].lower()))
    rows[z] = (rs, len(leads), len(disc))
big = max(ZONES, key=lambda z: len(rows[z][0]))
n = 0
plan = []
for z in ZONES:
    rs = rows[z][0]
    k = 2 if z == big else 1
    parts = [rs[i::k] for i in range(k)]
    for p in parts:
        n += 1
        json.dump(p, open(os.path.join(R, z, 'batch%d-leads.json' % n), 'w'), indent=1, ensure_ascii=False)
        plan.append((n, z, len(p)))
        print('batch%d (%s): %d leads: %s' % (n, z, len(p), '; '.join(r['name'] for r in p)))
for z in ZONES:
    print('%s: %d (%d from the leads file, %d from discovery)' % (z, len(rows[z][0]), rows[z][1], rows[z][2]))
json.dump([{'batch': b, 'zone': z, 'leads': c} for b, z, c in plan], open(os.path.join(H, 'batch-plan.json'), 'w'), indent=1)
