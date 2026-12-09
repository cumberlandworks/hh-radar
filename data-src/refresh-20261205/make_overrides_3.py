#!/usr/bin/env python3
"""fix37: the executor's review of Chrome retry pass B (research/recheck/chrome-retry-results-B.json) -> overrides-3.json.
Later override files win over earlier ones for the same window (Silo replaces overrides-1's low-confidence entry)."""
import json
R = json.load(open('research/recheck/chrome-retry-results-B.json'))
o = []
def take(vid, i, **extra):
    w = [x for x in R[vid]['windows'] if x['index'] == i][0]
    e = {'id': vid, 'index': i, 'result': w['result'], 'source_opened': w.get('source_opened'), 'quote': w.get('quote'),
         'new': w.get('new'), 'what_changed': w.get('what_changed'), 'tried': w.get('tried'), 'gone_evidence': w.get('gone_evidence')}
    e.update(extra)
    o.append({k: v for k, v in e.items() if v is not None})
take('ik-6336', 0, note='chain happy-hour PDF (summer 2026) matches; the chain page says $3 off dumplings and hummus, the PDF $2 off')
take('ik-2613', 0)
# Silo: the homepage flyer, read in the browser: "HAPPY HOUR Daily | 2PM-6PM | 10PM-11PM", six $8 deals.
take('nv-silo-920', 0, venue_source='https://www.silogulch.com/')
take('nv-silo-920', 1, venue_source='https://www.silogulch.com/')
# Commons Club: the hotel's own page settles the conflict: daily 3-6pm.
take('nv-commons-club-1', 0, venue_source='https://virginhotels.com/nashville/entertainment/local-love-happy-hour/',
     note='Virgin Hotels page: daily 3-6pm, $2 oysters, $8 wine, $5 drafts, $10 classic cocktails; the $9 bites are not in its text (Nashville Guru)')
# gone, confirmed in the browser on the venue site (Two Hands: socials have no posts; Virago: the site's menu tabs)
for vid, i, ev in [('ik-4949', 1, 'the venue page lists no Wine Down Wednesday (browser, Dec 8)'),
                   ('ik-4949', 2, 'the venue page lists brunch 8am-5pm with no bottomless bloody mary (browser, Dec 8)'),
                   ('ik-8946', 2, 'the mimosa carafe is a regular menu item; no all-day $39 offer (venue page, browser, Dec 8)'),
                   ('ik-8946', 3, 'no bottomless bloody mary on the venue page (browser, Dec 8)'),
                   ('ik-9318', 1, "the venue's menu tabs (Dinner, Maki-Sake Monday, Spirits, Wine, Cocktails) show no daily 5-7pm happy hour; Nashville Guru (Oct 27) lists only Maki-Sake Monday")]:
    take(vid, i, result='gone', gone_evidence=ev)
# COA: the Golden Hour seen on the venue site on Nov 4 is gone from it (fetch and browser); Monday now closed.
take('nv-coa-nashville-920', 0, result='gone',
     gone_evidence='the venue site and menu (browser, Dec 8) show no Golden Hour; on Nov 4 the same site listed Mon-Thu 4-6pm. Nashville Guru still has it (confirmed Sep 17, older than the venue page)')
o.append({'id': 'nv-coa-nashville-920', 'remove_venue': True, 'reason': 'no happy hour any more (the Golden Hour is gone from the venue site, Dec 2026 re-check)',
          'url': 'https://www.coagulch.com/menu', 'why': 'fix37 C2: gone on the venue site and menu in a browser; Instagram not checked'})
# still unreadable: low with a reason
for vid, i, why in [('ik-14440', 2, "Couldn't re-check in Dec 2026: the venue's site doesn't list its game-day specials"),
                    ('ik-14440', 3, "Couldn't re-check in Dec 2026: the venue's brunch page doesn't list this package"),
                    ('ik-17384', 0, "Couldn't re-check in Dec 2026: the venue's happy-hour flyer is no longer on its site")]:
    take(vid, i, result='couldnt_load', verify_reason=why)
json.dump(o, open('research/recheck/overrides-3.json', 'w'), indent=1, ensure_ascii=False)
print(len(o), 'overrides')
