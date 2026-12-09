#!/usr/bin/env python3
"""fix37 C1: fold the Chrome pass (research/inkind-new/hours-results-new.json, BRIEF-hours-chrome.md + a happy-hour look)
into the web research for the venues the web pass couldn't settle -> research/inkind-new/new-inkind-merged.json."""
import json
B = 'research/inkind-new/'
R = json.load(open(B + 'new-inkind.json'))
C = json.load(open(B + 'hours-results-new.json'))
D = '2026-12-08'
for v in R['venues']:
    c = C.get(v['name'])
    if not c:
        continue
    st = c.get('listing_status')
    if st == 'Permanently closed':
        v['still_operating'] = False
        v['notes'] = (v.get('notes') or '') + ' Chrome %s: Google listing "Permanently closed"; the site is a parked domain.' % D
        continue
    v['still_operating'] = True
    if c.get('hours'):
        v['hours'] = c['hours']
        v['hours_confidence'] = 'med'
        v['hours_sources'] = [{'url': 'Google listing (Chrome) ' + D, 'quote': (c.get('listing_note') or '')[:120], 'date': D}]
    hh = c.get('happy_hour') or {}
    if hh.get('found') is False and not v.get('windows'):
        v['windows'] = []
        v['verified_no_hh'] = True
        v['lunch_checked'] = True
        v['notes'] = ((v.get('notes') or '') + ' Chrome %s: the site (%s) shows no happy hour or lunch special.' % (D, hh.get('source'))).strip()
    if c.get('listing_note'):
        v['hours_notes'] = c['listing_note'][:300]
json.dump(R, open(B + 'new-inkind-merged.json', 'w'), indent=1, ensure_ascii=False)
for v in R['venues']:
    print(v['id'], v['name'][:32].ljust(32), 'op', v.get('still_operating'), 'hours', bool(v.get('hours')), 'win', None if v.get('windows') is None else len(v['windows']), 'nohh', v.get('verified_no_hh'))
