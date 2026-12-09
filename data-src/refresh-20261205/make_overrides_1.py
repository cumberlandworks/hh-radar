#!/usr/bin/env python3
"""fix37: the executor's review of the first-pass re-check (part 1, before the Chrome retries). Writes
research/recheck/overrides-1.json; build_recheck_corr.py reads the merged overrides.json."""
import json
V = {v['id']: v for v in json.load(open('venues-20261208-01-roster-corr.json'))['venues']}
D = '2026-12-08'
o = []
# Sunda: the venue's own page says the Nashville location closed (last service Nov 14): a dated closure source.
o.append({'id': 'nv-sunda-new-asian-592', 'remove_venue': True, 'reason': 'closed (the venue: "Our last service is planned for November 14th")',
          'url': 'https://sundanewasian.com/nashville/', 'why': 'fix37 C2: the venue page and its happy-hour page say Sunda Nashville is closed'})
# JWB Grill: the venue now posts 5-7pm but no deals; keep the deals (Guru, June 2026), low with a reason.
w = V['nv-jwb-grill-425']['windows'][0]
o.append({'id': 'nv-jwb-grill-425', 'index': 0, 'result': 'changed',
          'new': {'days': w['days'], 'start': '17:00', 'end': '19:00', 'area': w.get('area'), 'kind': w['kind'], 'deals': w['deals']},
          'what_changed': '16:00-18:00 -> 17:00-19:00 per the venue; the venue lists no deals, so the deals stay from Nashville Guru (June 2026)',
          'confidence': 'low', 'verify_reason': 'The venue now posts 5–7pm; the deals are from an older guide listing'})
# Pinewood: the venue page says both Mon-Thu (text) and every day (banner); Guru (Oct 20) says daily with these deals.
o.append({'id': 'nv-pinewood-social-33', 'index': 0, 'result': 'same', 'source_opened': 'https://nashvilleguru.com/businesses/pinewood-social',
          'venue_source': 'https://pinewoodsocial.com', 'confidence': 'low',
          'verify_reason': "The venue's page says both Mon–Thu and every day, 3–5pm",
          'note': 'venue page text says Mon-Thu 3-5, its banner says every day 3-5; Nashville Guru (confirmed 10/20/26) says daily with these deals; kept daily'})
# Barrel Proof: daily 4-6 now Tue-Sun, plus Monday all day (the menu: "MONDAY - ALL DAY HAPPY HOUR").
bp = V['nv-barrel-proof-1010']['windows'][0]
o.append({'id': 'nv-barrel-proof-1010', 'add_window': {
    'days': ['MON'], 'start': '11:00', 'end': 'close', 'area': None, 'kind': 'happy_hour', 'deals': bp['deals'],
    'sources': [{'url': 'https://www.barrelproofnash.com/menu', 'kind': 'venue', 'seen': D, 'confirmed': None}],
    'corroborated': False, 'confidence': 'med', 'notes': 'All day Monday.',
    'research_notes': 'Dec 2026 re-check: the menu says "MONDAY - ALL DAY HAPPY HOUR" and lists the $7 happy-hour drinks without separate Monday prices; from the 11am opening.'},
    'why': 'Monday all-day happy hour, new on the menu'})
# Silo w0 (daily now): its deals are an old guide copy until the Chrome read of the menu images (overrides-2 may replace this).
sw = V['nv-silo-920']['windows'][0]
o.append({'id': 'nv-silo-920', 'index': 0, 'result': 'changed', 'venue_source': 'https://www.silogulch.com/', 'source_opened': 'https://www.silogulch.com/',
          'new': {'days': ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'], 'start': '14:00', 'end': '18:00', 'area': None, 'kind': 'happy_hour', 'deals': sw['deals']},
          'what_changed': 'Mon-Thu -> daily (the venue: "HAPPY HOUR 2PM - 6PM DAILY"); deals still from Nashville Guru (June 2026)',
          'confidence': 'low', 'verify_reason': "Times from the venue's site; the deals are from an older guide listing"})
# Brugada: Google's panel shows the same happy hours today (the radar's source, per TJ's v2.7.1/v2.7.2 calls).
for i in range(3):
    o.append({'id': 'ik-9475', 'index': i, 'result': 'same',
              'source_opened': 'https://www.google.com/search?q=Brugada+Kitchen+%26+Bar+204+Commerce+St+Nashville',
              'note': "Google's listing read again Dec 8: the same happy-hour rows (Mon-Thu 4-6, Fri-Sat 3-5, Sun 4-6); the venue's site still doesn't mention a happy hour"})
# Brugada hours: Fri-Sat follow the venue site (and Google): 10am-2am. Mon-Thu stay as the venue posts them (TJ v2.7.2).
bh = dict(V['ik-9475']['hours']); bh['FRI'] = [['10:00', '02:00']]; bh['SAT'] = [['10:00', '02:00']]
o.append({'id': 'ik-9475', 'hours': {'result': 'changed', 'source': 'https://brugadabar.com/', 'new_hours': bh,
          'quote': 'Friday-Saturday 10 am - 2 am (venue site; Google agrees). Mon-Thu kept at the venue\'s 4:30-9pm (TJ, v2.7.2)'}})
# Prime + Proper: the venue says "Bar opens at 4pm daily"; Google's happy-hour rows say 4pm to close daily.
o.append({'id': 'nv-prime-proper-1000', 'hours': {'result': 'changed', 'source': 'https://primeandproperrestaurants.com/nashville/',
          'new_hours': {d: [['16:00', '22:00']] for d in ['SUN', 'MON', 'TUE', 'WED', 'THU']} | {d: [['16:00', '23:00']] for d in ['FRI', 'SAT']},
          'quote': 'Bar opens at 4pm daily (venue); dining room 5-10pm Sun-Thu, 4:30-11pm Fri-Sat'}})
# answer.: Google opens at 4:15 (its happy-hour rows 4:15-6); the venue's dinner closes 9pm Mon-Wed, 10pm Thu-Sat.
o.append({'id': 'nv-answer-132', 'hours': {'result': 'changed', 'source': 'https://www.answerrestaurant.com/',
          'new_hours': {d: [['16:15', '21:00']] for d in ['MON', 'TUE', 'WED']} | {d: [['16:15', '22:00']] for d in ['THU', 'FRI', 'SAT']},
          'quote': 'Dinner Mon-Wed 4:30-9pm, Thu-Sat 4:30-10pm (venue); Google listing opens 4:15pm Mon-Sat with happy hours 4:15-6pm'}})
# Miel: Google lists 4:30pm Tue-Fri (happy hours 4:30-6); the venue's dining room opens 5:30pm.
o.append({'id': 'nv-miel-restaurant-343', 'hours': {'result': 'changed', 'source': 'https://www.mielrestaurant.com/',
          'new_hours': {'TUE': [['16:30', '21:00']], 'WED': [['16:30', '21:00']], 'THU': [['16:30', '21:00']], 'FRI': [['16:30', '22:00']], 'SAT': [['17:30', '22:00']]},
          'quote': 'Venue: dinner Tue-Thu 5:30-9pm, Fri-Sat 5:30-10pm; happy hour Tue-Fri 4:30-6 (bar page); Google: Tue-Fri 4:30-10pm, happy hours Tue-Fri 4:30-6pm'}})
# Tailor: Google Thu-Sat 4:30-10pm, Sun 4:30-9pm (the venue's site contradicts itself).
o.append({'id': 'nv-tailor-620', 'hours': {'result': 'changed', 'source': 'Google listing 2026-12-08',
          'new_hours': {'THU': [['16:30', '22:00']], 'FRI': [['16:30', '22:00']], 'SAT': [['16:30', '22:00']], 'SUN': [['16:30', '21:00']]},
          'quote': 'Google: Thu-Sat 4:30-10PM, Sun 4:30-9PM; the venue site says 4:30pm Living Room and a 6pm footer'}})
json.dump(o, open('research/recheck/overrides-1.json', 'w'), indent=1, ensure_ascii=False)
print(len(o), 'overrides')
