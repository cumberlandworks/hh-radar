#!/usr/bin/env python3
"""fix40 addendum S5: 10 random windows of the two new Jonathan's (Smyrna, Murfreesboro), seeded.
fix39's make_spotcheck_rutherford.py would also draw fix39's own windows (checked the same day), so the pool here is
the addendum's ids only. Usage: python3 make_spotcheck_b.py <venues file> <out JSON> [--seed N]
"""
import json, random, sys
args = [a for a in sys.argv[1:] if not a.startswith('--')]
seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 401
if str(seed) in args:
    args.remove(str(seed))
vpath, out = args
IDS = {'nv-jonathans-grille-smyrna-160', 'nv-jonathans-grille-murfreesboro-2911'}
pool = []
for v in json.load(open(vpath))['venues']:
    if v['id'] not in IDS:
        continue
    for i, w in enumerate(v['windows']):
        pool.append({'key': '%s#%d' % (v['id'], i), 'zone': v['zone'], 'id': v['id'], 'name': v['name'],
                     'address': '%s, %s, TN %s' % (v['address'], v['city'], v['zip']), 'window_index': i,
                     'kind': w['kind'], 'days': w['days'], 'start': w['start'], 'end': w['end'], 'area': w.get('area'),
                     'deals': w['deals'], 'confidence': w['confidence'], 'notes': w.get('notes'),
                     'sources': [s['url'] for s in w['sources']]})
assert {p['id'] for p in pool} == IDS, 'both ids must be in the file'
pool.sort(key=lambda s: s['key'])
random.Random(seed).shuffle(pool)
pick = pool[:10]
json.dump(pick, open(out, 'w'), indent=1, ensure_ascii=False)
print('pool %d, picked %d: %s' % (len(pool), len(pick), '; '.join(p['key'] for p in pick)))
