"""fix41 C3/C4: the executor's review of the re-check results -> research/recheck/overrides.json.

Order: automatic skips (a `same` settled only by a third-party page keeps its dates), then the Chrome retries (A, B, C)
replace the web pass, then the hand decisions in HAND. Input shapes: build_recheck_corr.py's docstring.
Usage: python3 make_overrides.py <venues file>"""
import glob, json, sys, urllib.parse
V = {v['id']: v for v in json.load(open(sys.argv[1]))['venues']}
GUIDE = ('nashvilleguru', 'do615', 'thelocalround', 'opentable', 'yelp.', 'google.com/search', 'nashvillescene', 'visitmusiccity', 'tripadvisor', 'franklinis', 'totalhappyhour')
is_guide = lambda u: any(g in (u or '') for g in GUIDE)
BASE = {}
O = {}   # (id, index) -> override
for f in sorted(glob.glob('research/recheck/results/*.json')):
    for v in json.load(open(f))['venues']:
        for w in v['windows']:
            BASE[(v['id'], w['index'])] = w['result']
            if w['result'] == 'same' and is_guide(w.get('source_opened')) and not w.get('venue_source'):
                O[(v['id'], w['index'])] = {'skip_window': w['index'], 'why': 'same, settled only by ' + w['source_opened']}
for L in 'ABC':
    for vid, r in json.load(open('research/recheck/chrome-results-%s.json' % L)).items():
        if vid not in V:
            continue
        for w in r['windows']:
            k = (vid, w['index'])
            o = {x: w[x] for x in ('result', 'source_opened', 'quote', 'new', 'what_changed', 'tried') if x in w}
            o['index'] = w['index']
            if w['result'] == 'same' and is_guide(w.get('source_opened')):
                o = {'skip_window': w['index'], 'why': 'same, settled only by ' + w['source_opened']}
            if w['result'] == 'gone':
                o['gone_evidence'] = w.get('what_changed')
            O[k] = o
H = {}
exec(open('hand_overrides.py').read())
for k, o in O.items():
    if 'skip_window' not in o:
        o.setdefault('result', BASE[k])  # build_recheck_corr ignores an override with no result
out = [dict(o, id=k[0]) for k, o in O.items() if k[0] in V] + EXTRA + [{'id': i, 'hours': h} for i, h in H.items()]
json.dump(out, open('research/recheck/overrides.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), 'overrides;', sum('skip_window' in o for o in out), 'skips')
