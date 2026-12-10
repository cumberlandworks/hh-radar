#!/usr/bin/env python3
"""fix39 S5: draw 10 random new Murfreesboro & Smyrna windows for a fresh spot check (seeded, reproducible).

Usage: python3 make_spotcheck_rutherford.py <venues file> <out JSON> [--seed N] [--exclude <earlier sample JSON>,...]
New = every window of a non-inKind venue in zone rutherford checked 2026-12-10 (this run's adds). Rounds 2 and 3 pass
the earlier samples to --exclude, so each round draws windows not yet tested (the runbook's three-round rule; a pool of
24 can't give three disjoint draws of 10, so a third round takes what is left plus the ones just fixed).
"""
import json, random, sys
args = [a for a in sys.argv[1:] if not a.startswith('--')]
seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 39
excl = sys.argv[sys.argv.index('--exclude') + 1].split(',') if '--exclude' in sys.argv else []
for x in [str(seed)] + ([','.join(excl)] if excl else []):
    if x in args:
        args.remove(x)
vpath, out = args
seen = set()
for e in excl:
    seen |= {s['key'] for s in json.load(open(e))}
pool = []
for v in json.load(open(vpath))['venues']:
    if v['zone'] != 'rutherford' or v['inkind'] or v.get('checked') != '2026-12-10':
        continue
    for i, w in enumerate(v['windows']):
        key = '%s#%d' % (v['id'], i)
        if key in seen:
            continue
        pool.append({'key': key, 'id': v['id'], 'name': v['name'],
                     'address': '%s, %s, TN %s' % (v['address'], v['city'], v['zip']), 'window_index': i,
                     'kind': w['kind'], 'days': w['days'], 'start': w['start'], 'end': w['end'], 'area': w.get('area'),
                     'deals': w['deals'], 'confidence': w['confidence'], 'posted_week': w.get('posted_week'),
                     'notes': w.get('notes'), 'sources': [s['url'] for s in w['sources']]})
random.Random(seed).shuffle(pool)
pick = pool[:10]
json.dump(pick, open(out, 'w'), indent=1, ensure_ascii=False)
print('pool %d, picked %d: %s' % (len(pool), len(pick), '; '.join(p['key'] for p in pick)))
