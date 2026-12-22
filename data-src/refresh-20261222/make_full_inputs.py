#!/usr/bin/env python3
"""fix41 C3 widened (8 of 60 drifted): every window not already re-opened by the sample or watchlist passes, in up to 7
zone-ordered groups of about equal window counts. Same input shape as make_inputs_fix41.py."""
import json, glob, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'refresh-20261205'))
from make_recheck_inputs import dom, kind_of
R = 'research/recheck/'
data = json.load(open('../../venues.json')); done = set()
for g in ('s1-sample', 's2-sample', 'w1-watch', 'w2-watch'):
    for v in json.load(open(R + 'results/%s.json' % g))['venues']:
        done |= {(v['id'], w['index']) for w in v['windows']}
hours_done = {i for i, _ in done}
ORDER = ['gulch', 'downtown', 'east', 'north', 'south', 'west', 'franklin', 'rutherford', 'wilson', 'sumner', 'southeast', 'outer']
items = []
for v in sorted(data['venues'], key=lambda v: (ORDER.index(v['zone']), v['name'].split(' ')[0].lower())):
    if v['id'] == 'ik-13929': continue  # closed
    idx = [i for i in range(len(v['windows'])) if (v['id'], i) not in done]
    if not idx: continue
    sd = dom(v.get('official_site') or ''); hs = v.get('hours_source') or ''; own = None
    for tok in hs.split():
        if tok.startswith('http') and sd and sd in dom(tok): own = tok.rstrip(').,;')
    it = {k: v.get(k) for k in ('id', 'name', 'inkind', 'address', 'city', 'zip', 'official_site', 'hours', 'hours_source')}
    it.update(recheck_hours_from=None if v['id'] in hours_done else own, windows=[])
    for i in idx:
        w = v['windows'][i]; ss = [{'url': s if isinstance(s, str) else s['url'], 'kind': kind_of(s, sd)} for s in w['sources']]
        f = next((s['url'] for s in ss if s['kind'] != 'guide'), None)
        ww = {'index': i, 'sources': ss, 'open_first': f or ss[0]['url'], 'guide_only': f is None}
        ww.update({k: w.get(k) for k in ('kind', 'days', 'start', 'end', 'area', 'deals', 'confidence', 'last_verified', 'notes', 'verify_reason') if w.get(k) is not None})
        it['windows'].append(ww)
    items.append(it)
N = 7; tot = sum(len(i['windows']) for i in items); cost = lambda i: 1 + len(i['windows']) * .3
T = sum(map(cost, items)); acc = 0; groups = [[] for _ in range(N)]
for it in items:
    groups[min(N - 1, int(acc / T * N))].append(it); acc += cost(it)
for n, g in enumerate(groups, 1):
    json.dump({'group': 'f%d' % n, 'venues': g}, open(R + 'inputs/f%d.json' % n, 'w'), indent=1, ensure_ascii=False)
    print('f%d venues %d windows %d %s..%s' % (n, len(g), sum(len(i['windows']) for i in g), g[0]['name'], g[-1]['name']))
print('already done', len(done), 'to do', tot)
