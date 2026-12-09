#!/usr/bin/env python3
"""fix37 C5: draw 20 random changed and 20 random unchanged windows for a fresh spot check (seeded, reproducible).

Usage: python3 make_spotcheck.py <venues file> <tally JSON> <corrections JSON> <out JSON> [--seed N] [--exclude key,key]
changed = windows the re-check changed or added; unchanged = windows it found the same.
"""
import json, random, sys
args = [a for a in sys.argv[1:] if not a.startswith('--')]
seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 37
excl_arg = sys.argv[sys.argv.index('--exclude') + 1] if '--exclude' in sys.argv else ''
excl = set(excl_arg.split(',')) - {''}
for x in (str(seed), excl_arg):
    if x and x in args: args.remove(x)
vpath, tpath, cpath, out = args
V = {v['id']: v for v in json.load(open(vpath))['venues']}
corr = json.load(open(cpath))
changed, same = [], []
for c in corr:
    if c.get('remove') or c['id'] not in V:
        continue
    why = c.get('why', '')
    v = V[c['id']]
    if 'window_index' in c and not c.get('annotate'):
        (changed if why.startswith('changed') else same if why.startswith('same') else []).append((c['id'], c['window_index']))
    elif 'add_window' in c:
        # added windows sit at the end of the venue's list; find it by days/start
        aw = c['add_window']
        for i, w in enumerate(v['windows']):
            if w['days'] == sorted(aw['days'], key=['MON','TUE','WED','THU','FRI','SAT','SUN'].index) and w['start'] == aw['start']:
                changed.append((c['id'], i))
keyed = lambda L: [x for x in dict.fromkeys(L) if '%s#%d' % x not in excl and x[1] < len(V[x[0]]['windows'])]
changed, same = keyed(changed), keyed(same)
rng = random.Random(seed)
pick = [('changed', x) for x in rng.sample(changed, 20)] + [('unchanged', x) for x in rng.sample(same, 20)]
items = []
for st, (vid, i) in pick:
    v = V[vid]; w = v['windows'][i]
    items.append({'key': '%s#%d' % (vid, i), 'set': st, 'venue': v['name'], 'address': '%s, %s' % (v['address'], v['city']),
                  'official_site': v.get('official_site'), 'days': w['days'], 'start': w['start'], 'end': w['end'],
                  'area': w.get('area'), 'kind': w['kind'], 'deals': w.get('deals'),
                  'sources': [s if isinstance(s, str) else s['url'] for s in w.get('sources', [])]})
json.dump(items, open(out, 'w'), indent=1, ensure_ascii=False)
print('pool: changed %d, unchanged %d; drew %d (seed %d)' % (len(changed), len(same), len(items), seed))
