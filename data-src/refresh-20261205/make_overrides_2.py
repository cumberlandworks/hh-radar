#!/usr/bin/env python3
"""fix37: the executor's review of Chrome retry pass A (research/recheck/chrome-retry-results-A.json) -> overrides-2.json."""
import json
V = {v['id']: v for v in json.load(open('venues-20261208-01-roster-corr.json'))['venues']}
R = json.load(open('research/recheck/chrome-retry-results-A.json'))
o = []
def from_retry(vid, i, **extra):
    w = [x for x in R[vid]['windows'] if x['index'] == i][0]
    e = {'id': vid, 'index': i, 'result': w['result'], 'source_opened': w.get('source_opened'), 'quote': w.get('quote'),
         'new': w.get('new'), 'what_changed': w.get('what_changed'), 'tried': w.get('tried')}
    e.update(extra)
    o.append({k: v for k, v in e.items() if v is not None})
# taken as the browser read them
from_retry('ik-19205', 0)                                   # NoWhere Special: Fri 5-9pm, new deals
from_retry('ik-16870', 0)                                   # Mr. J's Franklin: beer bucket gone
from_retry('nv-sedona-taphouse-1120', 0)                    # Sedona: Nov 9 2026 menu
from_retry('nv-p-f-changs-439', 0, note='chain happy-hour page (tiers match); Mon-Fri 3-6 from a press article, no Franklin page')
from_retry('ik-16088', 1, note="venue site confirms Wine Down Wednesday (live music paused for winter); half-price bottles from event listings")
from_retry('nv-beyond-the-edge-112', 4)
from_retry('ik-13114', 0, note='happy-hour page deals and prices match; the page text shows no days or times')
# Mockingbird: the happy-hour page shows the food half (daily 4-6, all 11 items, same prices); drinks aren't on it.
from_retry('ik-12668', 0, result='same', note='happy-hour page (browser): food daily 4-6pm, all 11 items at the same prices; the drink deals are not on that page')
# Live Oak: "MONDAY- FRIDAY UNTIL 6PM", and the site now says closed Mon-Tue: Wed-Fri from the 11am opening.
lo = [x for x in R['ik-12245']['windows'] if x['index'] == 0][0]
o.append({'id': 'ik-12245', 'index': 0, 'result': 'changed', 'source_opened': lo['source_opened'], 'quote': lo['quote'],
          'new': dict(lo['new'], days=['WED', 'THU', 'FRI'], start='11:00', end='18:00'),
          'what_changed': 'drink menu: "Monday- Friday until 6PM" (no start; from the 11am opening) and the site now says closed Mon-Tue, so Wed-Fri 11am-6pm; Tito\'s $5 -> $6; tea shots and $1 off drafts gone; new $4-$5 drinks'})
o.append({'id': 'ik-12245', 'index': 1, 'result': 'gone', 'source_opened': lo['source_opened'],
          'gone_evidence': 'folded into the one Mon-Fri until 6PM happy hour (window 0)'})
o.append({'id': 'ik-12245', 'hours': {'result': 'changed', 'source': 'https://liveoaknashville.com/',
          'new_hours': {k: v for k, v in V['ik-12245']['hours'].items() if k not in ('MON', 'TUE')},
          'quote': 'Mon-Tue Closed, Wed-Thu 11AM-12AM, Fri-Sat 11AM-1AM, Sun 11AM-12AM (browser, 2026-12-08)'}})
# still unreadable in the browser: low with a reason (watchlist)
for vid, i, why in [('ik-14558', 0, "Couldn't re-check in Dec 2026: the venue's menus no longer show a happy hour"),
                    ('ik-14947', 0, "Couldn't re-check in Dec 2026: the venue's post is behind Instagram's login"),
                    ('ik-18632', 0, "Couldn't re-check in Dec 2026: the venue's menu page didn't show its lunch plate"),
                    ('ik-13745', 0, "Couldn't re-check in Dec 2026: the venue's happy-hour page is a placeholder"),
                    ('nv-ramones-oyster-bar-and-citrus-club-625', 0, "Couldn't re-check in Dec 2026: the venue's page no longer shows a happy hour"),
                    ('nv-ramones-oyster-bar-and-citrus-club-625', 1, "Couldn't re-check in Dec 2026: the venue's page no longer shows a happy hour")]:
    o.append({'id': vid, 'index': i, 'result': 'couldnt_load', 'verify_reason': why, 'tried': [x for x in R[vid]['windows'] if x['index'] == i][0].get('tried')})
json.dump(o, open('research/recheck/overrides-2.json', 'w'), indent=1, ensure_ascii=False)
print(len(o), 'overrides')
