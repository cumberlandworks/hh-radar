"""fix41 C7: draw 20 windows (seeded) from everything changed or added in this run.
Usage: python3 make_spotcheck.py <venues file> <out JSON> [--seed N] [--exclude key,key]"""
import json, random, sys
a = sys.argv[1:]; opt = lambda n, d: a[a.index(n) + 1] if n in a else d
seed = int(opt('--seed', '41')); excl = set(opt('--exclude', '').split(','))
V = {v['id']: v for v in json.load(open(a[0]))['venues']}
P = {v['id']: v for v in json.load(open('venues-20261222-01-roster-corr.json'))['venues']}
F = ('days', 'start', 'end', 'area', 'kind', 'deals')
sig = lambda w: json.dumps([w.get(k) for k in F], sort_keys=True)
same_id = {'ik-23987': 'nv-cherries-839'}
pool = []
for vid, v in V.items():
    old = {sig(w) for w in P.get(same_id.get(vid, vid), {'windows': []})['windows']}
    pool += [(vid, i) for i, w in enumerate(v['windows']) if sig(w) not in old]
left = [x for x in sorted(pool) if '%s#%d' % x not in excl]
pick = random.Random(seed).sample(left, min(20, len(left)))
items = []
for vid, i in pick:
    v = V[vid]; w = v['windows'][i]
    items.append({'key': '%s#%d' % (vid, i), 'venue': v['name'], 'address': '%s, %s' % (v['address'], v['city']), 'official_site': v.get('official_site'),
                  **{k: w.get(k) for k in F}, 'paused': w.get('paused'), 'temp_closed': v.get('temp_closed'),
                  'sources': [s if isinstance(s, str) else s['url'] for s in w['sources']], 'confidence': w['confidence'], 'verify_reason': w.get('verify_reason')})
json.dump({'items': items}, open(a[1], 'w'), indent=1, ensure_ascii=False)
print('pool', len(pool), 'drawn', len(items)); print([x['key'] for x in items])
