#!/usr/bin/env python3
"""fix37: the numbers for the CHANGELOG and the report (before = refresh-20261102 franklin-corr4, after = 04-inkind-new)."""
import collections, glob, json
B = json.load(open('../refresh-20261102/venues-v2-07-franklin-corr4.json'))['venues']
A = json.load(open('venues-20261208-04-inkind-new.json'))['venues']
bi, ai = {v['id']: v for v in B}, {v['id']: v for v in A}
out = {}
def counts(V):
    return {'venues': len(V), 'inkind': sum(v['inkind'] for v in V), 'non_inkind': sum(not v['inkind'] for v in V),
            'windows': sum(len(v['windows']) for v in V),
            'windows_inkind': sum(len(v['windows']) for v in V if v['inkind']),
            'windows_non_inkind': sum(len(v['windows']) for v in V if not v['inkind'])}
out['before'], out['after'] = counts(B), counts(A)
zones = sorted({v['zone'] for v in A + B})
t = json.load(open('research/recheck/tally-02-recheck.json'))
bz = {}
for z in zones:
    added = [v['name'] for v in A if v['zone'] == z and v['id'] not in bi]
    removed = [v['name'] for v in B if v['zone'] == z and v['id'] not in ai]
    bz[z] = {'venues_before': sum(1 for v in B if v['zone'] == z), 'venues_after': sum(1 for v in A if v['zone'] == z),
             'windows_before': sum(len(v['windows']) for v in B if v['zone'] == z),
             'windows_after': sum(len(v['windows']) for v in A if v['zone'] == z),
             'added': added, 'removed': removed, 'c2': t['by_zone'].get(z, {})}
out['by_zone'] = bz
# first pass (agents only) vs final
fp = collections.Counter()
for f in glob.glob('research/recheck/results/*.json'):
    for rv in json.load(open(f))['venues']:
        for w in rv['windows']:
            fp[w['result']] += 1
out['c2_first_pass'] = dict(fp)
out['c2_final'] = {k: t[k] for k in ('same', 'changed', 'gone', 'couldnt_load', 'skipped', 'guide_switch', 'guide_same_kept_dates')}
out['c2_hours'], out['c2_no_hh'] = t['hours'], t['no_hh']
cl = {}
for f in glob.glob('research/closure/closure-results-*.json'):
    cl.update(json.load(open(f)))
out['c3_web'] = dict(collections.Counter(r['status'] for r in cl.values()))
bn = {}
for f in sorted(glob.glob('research/closure/banner-results-*.json')):
    bn.update(json.load(open(f)))
unclear = {n for n, r in cl.items() if r['status'] == 'unclear'}
out['c3_banner_on_unclear'] = dict(collections.Counter(bn[n]['listing_status'] for n in unclear if n in bn))
out['c3_unclear_not_bannered'] = sorted(n for n in unclear if n not in bn)
json.dump(out, open('research/stats-20261208.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: out[k] for k in out if k != 'by_zone'}, indent=1))
for z, d in bz.items():
    print(z, d['venues_before'], '->', d['venues_after'], '| windows', d['windows_before'], '->', d['windows_after'], '| +', len(d['added']), '-', len(d['removed']), '| c2', d['c2'])
