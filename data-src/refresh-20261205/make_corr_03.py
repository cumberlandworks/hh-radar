#!/usr/bin/env python3
"""fix37 C3 + C4: closure-check and watchlist corrections (step 03 of the chain), for apply_corrections.py.

Reads research/closure/banner-results-*.json (Google banners, Chrome) and closure-results-*.json (web), plus the
executor's calls below. Writes research/closure/corrections-03-closure.json.
Rule (TJ 2026-11-04): remove only on a dated closure source or Google "Permanently closed"/"Relocated"; a temporary
closure keeps the venue and gets `temp_closed` (open-ended allowed, with `seen`).
"""
import glob, json, urllib.parse
D = '2026-12-08'
V = {v['id']: v for v in json.load(open('venues-20261208-02-recheck-corr.json'))['venues']}
banner = {}
for f in sorted(glob.glob('research/closure/banner-results-*.json')):
    banner.update(json.load(open(f)))
todo = {}
for f in sorted(glob.glob('research/closure/banner-todo-*.json')):
    for t in json.load(open(f)):
        todo[t['name']] = t
c = []
removed = set()
for name, b in banner.items():
    vid = b.get('id') or (todo.get(name) or {}).get('id')
    if not vid or vid not in V:
        continue  # a watchlist venue not on the radar (Kokomo, Granite City, Curio) or a new inKind row (615chuTNey)
    st = b.get('listing_status')
    q = urllib.parse.quote_plus(b.get('query') or '%s %s' % (name, V[vid]['address']))
    url = 'https://www.google.com/search?q=' + q
    if st in ('Permanently closed', 'Relocated'):
        c.append({'id': vid, 'remove': True, 'reason': 'Google listing: "%s" (read %s)' % (st, D), 'url': url,
                  'why': 'fix37 C3 closure check: %s' % (b.get('note') or '')})
        removed.add(vid)
    elif st == 'Temporarily closed':
        c.append({'id': vid, 'temp_closed': {'from': D, 'note': 'Google listing says temporarily closed', 'source': url, 'seen': D},
                  'why': 'fix37 C3: Google "Temporarily closed" (%s)' % (b.get('note') or '')})
# closures the re-check found on the venues' own pages (C2 closure signs)
c.append({'id': 'ik-14442', 'temp_closed': {'from': D, 'note': 'Closed for the season (no reopening date posted)',
          'source': 'https://www.playdatenash.com/', 'seen': D}, 'why': 'the venue home page: "CLOSED FOR THE SEASON"'})
c.append({'id': 'nv-weho-provisions-co-601', 'temp_closed': {'from': '2026-12-07', 'note': 'Temporarily closed to focus on TheMixRoom (no reopening date posted)',
          'source': 'https://wehoprovisionsco.com', 'seen': D}, 'why': 'the venue site: "temporarily closed as of Monday, December 7th"'})
# hours notes for the resolved mismatches (C4)
c.append({'id': 'nv-prime-proper-1000', 'venue_set': {'hours_notes': 'Bar opens at 4pm daily (venue site); the dining room opens at 5pm Sun-Thu and 4:30pm Fri-Sat. Google lists happy hours daily from 4pm.'},
          'why': 'C4: hours mismatch settled by the venue\'s own "Bar opens at 4pm daily"'})
c.append({'id': 'nv-answer-132', 'venue_set': {'hours_notes': "Opens at 4:15pm for the bar-top happy hour (Google listing, which also lists happy hours 4:15-6pm Mon-Sat); the venue's dinner starts at 4:30pm."},
          'why': 'C4: hours mismatch settled by the Google listing (opens 4:15)'})
c.append({'id': 'nv-miel-restaurant-343', 'venue_set': {'hours_notes': "The bar opens at 4:30pm Tue-Fri (Google listing, and the venue's bar page happy hour); the dining room opens at 5:30pm (venue site)."},
          'why': 'C4: hours mismatch settled by the Google listing (opens 4:30 Tue-Fri)'})
c = [x for x in c if not (x['id'] in removed and not x.get('remove'))]
json.dump(c, open('research/closure/corrections-03-closure.json', 'w'), indent=1, ensure_ascii=False)
for x in c:
    print(x['id'], V[x['id']]['name'], '|', 'REMOVE' if x.get('remove') else ('temp_closed' if 'temp_closed' in x else 'venue_set'), '|', x.get('why', '')[:120])
