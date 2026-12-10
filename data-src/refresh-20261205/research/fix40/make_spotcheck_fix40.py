#!/usr/bin/env python3
"""fix40 S5: draw 10 random new windows across wilson, sumner and southeast, at least 2 from each zone (paste), for a
fresh spot check (seeded, reproducible).

Usage: python3 make_spotcheck_fix40.py <venues file> <out JSON> [--seed N] [--exclude <earlier sample JSON>,...]
New = every window of a non-inKind venue in those zones checked 2026-12-10 (this run's adds). Rounds 2 and 3 pass the
earlier samples to --exclude, so each round draws windows not yet tested (the runbook's three-round rule).
Draw: shuffle each zone's pool with the seed, take 2 from each zone (fewer if a zone has fewer left), then fill to 10
from the rest of the shuffled combined pool.
"""
import json, random, sys
ZONES = ['wilson', 'sumner', 'southeast']
args = [a for a in sys.argv[1:] if not a.startswith('--')]
seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 40
excl = sys.argv[sys.argv.index('--exclude') + 1].split(',') if '--exclude' in sys.argv else []
for x in [str(seed)] + ([','.join(excl)] if excl else []):
    if x in args:
        args.remove(x)
vpath, out = args
seen = set()
for e in excl:
    seen |= {s['key'] for s in json.load(open(e))}
pool = {z: [] for z in ZONES}
for v in json.load(open(vpath))['venues']:
    if v['zone'] not in ZONES or v['inkind'] or v.get('checked') != '2026-12-10':
        continue
    for i, w in enumerate(v['windows']):
        key = '%s#%d' % (v['id'], i)
        if key in seen:
            continue
        pool[v['zone']].append({'key': key, 'zone': v['zone'], 'id': v['id'], 'name': v['name'],
                     'address': '%s, %s, TN %s' % (v['address'], v['city'], v['zip']), 'window_index': i,
                     'kind': w['kind'], 'days': w['days'], 'start': w['start'], 'end': w['end'], 'area': w.get('area'),
                     'deals': w['deals'], 'confidence': w['confidence'], 'posted_week': w.get('posted_week'),
                     'notes': w.get('notes'), 'sources': [s['url'] for s in w['sources']]})
rng = random.Random(seed)
for z in ZONES:
    pool[z].sort(key=lambda s: s['key'])
    rng.shuffle(pool[z])
pick = []
for z in ZONES:
    pick += pool[z][:2]
rest = [s for z in ZONES for s in pool[z][2:]]
rng.shuffle(rest)
pick += rest[:10 - len(pick)]
json.dump(pick, open(out, 'w'), indent=1, ensure_ascii=False)
print('pool %s, picked %d: %s' % ({z: len(pool[z]) for z in ZONES}, len(pick), '; '.join(p['key'] for p in pick)))
