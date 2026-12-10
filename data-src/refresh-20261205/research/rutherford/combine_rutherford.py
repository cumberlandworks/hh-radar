#!/usr/bin/env python3
"""fix39: combine Murfreesboro & Smyrna's four S1 batches into research/research-rutherford.json, with the executor's fixes.

Generic (as fix31-33): HTML entities in names and deals, corroborated only with 2+ sources, empty notes dropped,
24:00+ normalized, a not_added `note` moved to `detail`. Then every hand-off was opened on the Mac (PDFs and images in
research/rutherford/pdf/, thread folder only) or in TJ's Chrome (chrome-pages.json), so merge_v2zone.py's
unopened-menu check passes.
Order: make_batches.py -> (S1) -> this -> geocode_v2zone.py -> finish_rutherford.py -> apply_google_hours.py
-> merge_v2zone.py --out ../../venues-20261210-08-rutherford.json -> apply_corrections.py (S4b, if anything).
"""
import json, html, os
H = os.path.dirname(os.path.abspath(__file__))
D = '2026-12-10'
WEEK = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
out = {'added': [], 'not_added': []}
for i in range(1, 5):
    b = json.load(open(os.path.join(H, 'batch%d-out.json' % i)))
    out['added'] += b['added']; out['not_added'] += b['not_added']
FIX = {'24:00': '00:00', '25:00': '01:00', '26:00': '02:00'}
log = []
for v in out['added']:
    for k in ('lead', 'name', 'address'):
        v[k] = html.unescape(v[k])
    if 'hours_note' in v:
        v['hours_notes'] = v.pop('hours_note')
    for d, rs in (v.get('hours') or {}).items():
        for r in rs:
            if r[1] in FIX:
                log.append('%s %s end %s -> %s' % (v['name'], d, r[1], FIX[r[1]])); r[1] = FIX[r[1]]
    for w in v['windows']:
        for dl in w['deals']:
            dl['desc'] = html.unescape(dl['desc'])
        w['research_notes'] = html.unescape(w.get('research_notes') or '') or None
        if w.get('corroborated') and len(w['sources']) < 2:
            w['corroborated'] = False; log.append('%s: corroborated false (one source)' % v['name'])
        if not w.get('notes'):
            w.pop('notes', None)
        if not w.get('research_notes'):
            w.pop('research_notes', None)
for n in out['not_added']:
    n['lead'] = html.unescape(n['lead'])
    if n.get('note'):  # batch 4 put its hand-offs in `note`; the merge reads `detail`
        n['detail'] = n.pop('note')
by = {v['lead']: v for v in out['added']}
na = {n['lead']: n for n in out['not_added']}


def src(url, kind='venue', confirmed=None):
    return {'url': url, 'kind': kind, 'seen': D, 'confirmed': confirmed}


def drop(lead, reason, url, detail):
    v = by.pop(lead)
    out['added'].remove(v)
    out['not_added'].append({'lead': lead, 'reason': reason, 'url': url, 'detail': detail})


def undrop(lead, rec):
    """A lead a researcher left out that the executor's own read of the venue's source puts in."""
    out['not_added'].remove(na.pop(lead))
    rec['lead'] = lead
    out['added'].append(rec); by[lead] = rec


# Hank's Honky Tonk: the only happy-hour source is a Murfreesboro Pulse round-up published 2026-06-04 that marks no
# entry as confirmed. Brief step 3 takes a guide only when "the guide itself marks [it] as confirmed in 2026"; every
# guide window on the radar so far rests on such a mark (Nashville Guru's "last confirmed"), and the Champy's
# researcher declined the same article for that reason. Strict reading, as the researcher flagged: not added.
drop("Hank's Honky Tonk", 'guide not confirmed in 2026', 'https://boropulse.com/2026/06/happyhour/',
     "fix39 executor: the venue's site shows no happy hour; the only source with times is The Murfreesboro Pulse's round-up "
     '(published 2026-06-04) with no confirmed mark on the entry (brief step 3). Restaurantjump lists 2-6pm daily, undated.')

# Puckett's Murfreesboro: the bar menu PDF the researcher handed off ("071326-Murfreesboro-Bar-Menu.pdf", footer
# "BORO 071326", i.e. 13 July 2026) read on the Mac (pdf2txt.swift), page 4: "BLUE RAIDER HAPPY HOUR MONDAY-FRIDAY,
# 3-6PM": $2 off all draft & bottle beers, $7 A. Marshall Family Wines, $2 off all other wines & Puckett's Cocktails,
# HAPPY HOUR BITES $8 (fried pickles, fried green beans, smoked sliders, half dozen wings). It agrees with the location
# page; a 2026 menu, so high.
w = by["Puckett's Restaurant"]['windows'][0]
PDF = 'https://www.puckettsrestaurant.com/s/071326-Murfreesboro-Bar-Menu.pdf'
w['sources'].append(src(PDF))
w['confidence'] = 'high'
w['corroborated'] = True
w['notes'] = 'Called Blue Raider Happy Hour.'
w['research_notes'] = ("Murfreesboro location page: Mon-Fri 3-6pm with these deals. fix39: the executor read the linked bar menu PDF "
    "(footer 'BORO 071326', July 2026) on the Mac, page 4: 'BLUE RAIDER HAPPY HOUR MONDAY-FRIDAY, 3-6PM', $2 off draft and bottle "
    "beers, $7 A. Marshall Family Wines, $2 off other wines and Puckett's cocktails, $8 happy hour bites. Same as the page; "
    "a 2026 menu, so high.")
w['deals'][3]['desc'] = '$8 bites: fried pickles, fried green beans, smoked sliders or half dozen wings'

# Drake's Murfreesboro: the happy-hour page (event/happy-hour-6) read on the Mac (curl): "Available at participating
# locations listed below", 6 food and 8 drink deals, "Mon-fri 2pm-5pm & 9pm-close", and the list names "Murfreesboro,
# TN". The same deals cover both windows (the page gives one deal list with both times). Undated: med.
HH = 'https://drakescomeplay.com/event/happy-hour-6/'
DEALS = [
    {'type': 'food', 'desc': '$2 O.G. Mini Burger (limit 10)', 'price': 2},
    {'type': 'food', 'desc': '$6 small BLT tots', 'price': 6},
    {'type': 'food', 'desc': '$6 small fried pickles', 'price': 6},
    {'type': 'food', 'desc': '$10 Sushi & Sapporo: 16 oz Sapporo and a California roll', 'price': 10},
    {'type': 'food', 'desc': '$10 Tailgate Burger with fries', 'price': 10},
    {'type': 'food', 'desc': "$10 Pints & Bites: 16 oz All American Lager and boneless bites", 'price': 10},
    {'type': 'drink', 'desc': '$2 Busch Light', 'price': 2},
    {'type': 'drink', 'desc': "$3 Drake's All American Lager, 16 oz", 'price': 3},
    {'type': 'drink', 'desc': '$4 house wine', 'price': 4},
    {'type': 'drink', 'desc': '$6 Pixy Stix Martini', 'price': 6},
    {'type': 'drink', 'desc': '$6 Old Fashioned', 'price': 6},
    {'type': 'drink', 'desc': '$8 Espresso Martini', 'price': 8},
    {'type': 'drink', 'desc': 'Half-price bottled wine', 'price': None},
]
for w in by["Drake's Murfreesboro"]['windows']:
    w['deals'] = [dict(x) for x in DEALS]
    w['notes'] = 'Chain-wide pricing at participating locations; the page names Murfreesboro.'
    w['research_notes'] = ("Location page (2614 Roby Corlew Ln): 'Happy Hour ... Available Mon-Fri 2pm-5pm & 9pm-close'. fix39: the executor "
        "read the happy-hour page on the Mac: 'Available at participating locations listed below', one deal list for "
        "'Mon-fri 2pm-5pm & 9pm-close', locations Murfreesboro TN, Cookeville TN and two in Kentucky. Undated pages, so med.")

# Toot's: toots.com links ONE drink menu for every location, "Toots-Drink-Menu-2025.pdf" (40th anniversary, 1985-2025).
# Its text layer misses the happy-hour panel, so the executor rendered page 1 (sips) and read it: "TOOT'S HAPPY HOUR
# 8PM TO CLOSE EVERY NIGHT! No Liquor & Wine Discount After 10pm"; "2 FOR 1 Draft Beer, Well Drinks (one shot),
# Daiquiri's, House Wine (Peter Vella)"; "$10.00 Tri-cycle Samplers from 8 till Close"; page 2: "Items with our clock
# mean they are 2 for 1 at Happy Hour". The 2026 location menus (0826) are food menus with soft drinks only, so they
# say nothing either way. A pre-2026 menu: low (brief step 14). The Toot's West researcher found it; the Broad Street and
# South researchers missed it (they saw the "Happy Hour" logo with no times). Same rule for all four Murfreesboro-area
# locations on the site; Toot's Smyrna (301 Sam Ridley Pkwy W) was not a lead and is added from the same page.
TMENU = 'https://toots.com/wp-content/uploads/2025/08/Toots-Drink-Menu-2025.pdf'
TDEALS = [
    {'type': 'drink', 'desc': '2-for-1 draft beer', 'price': None},
    {'type': 'drink', 'desc': '2-for-1 well drinks (one shot)', 'price': None},
    {'type': 'drink', 'desc': '2-for-1 daiquiris', 'price': None},
    {'type': 'drink', 'desc': '2-for-1 house wine (Peter Vella)', 'price': None},
    {'type': 'drink', 'desc': '2-for-1 cocktails marked with the clock', 'price': None},
    {'type': 'food', 'desc': '$10 Tri-cycle Samplers', 'price': 10},
]
TNOTES = ("Deals from Toot's 2025 drink menu, still linked from its site (one drink menu for every Toot's). "
          'Every night, 8pm to close; no liquor or wine discount after 10pm.')
TRN = ("fix39: the executor rendered page 1 of toots.com's one drink menu, Toots-Drink-Menu-2025.pdf (40th anniversary, "
       "1985-2025), and read it: 'HAPPY HOUR 8PM TO CLOSE EVERY NIGHT! No Liquor & Wine Discount After 10pm', 2 for 1 draft "
       "beer, well drinks, daiquiris, house wine; $10 Tri-cycle Samplers from 8 till close; page 2: clock items are 2 for 1 at "
       "happy hour. The 2026 location menus are food menus. A pre-2026 menu, so low.")
THOURS = {d: [['11:00', '23:00']] for d in ('SUN', 'MON', 'TUE', 'WED', 'THU')}
THOURS.update({d: [['11:00', '00:00']] for d in ('FRI', 'SAT')})


def toots(name, address, city, zp):
    return {'name': name, 'city': city, 'neighborhood': city, 'address': address, 'zip': zp,
            'official_site': 'https://toots.com/', 'status': 'open', 'hours': json.loads(json.dumps(THOURS)),
            'hours_confidence': 'high', 'hours_source': 'researched %s (high confidence): https://toots.com/' % D,
            'windows': [{'days': WEEK[:], 'start': '20:00', 'end': 'close', 'area': None, 'kind': 'happy_hour',
                         'deals': [dict(x) for x in TDEALS], 'sources': [src(TMENU), src('https://toots.com/')],
                         'last_verified': D, 'corroborated': False, 'confidence': 'low', 'notes': TNOTES,
                         'research_notes': TRN}]}


t = by['Toots West']
t['windows'] = toots(t['name'], t['address'], 'Murfreesboro', t['zip'])['windows']
t['hours'] = json.loads(json.dumps(THOURS))
undrop("Toot's Broad Street", toots("Toot's Broad Street", '860 NW Broad St', 'Murfreesboro', '37129'))
undrop("Toot's South", toots("Toot's South", '2992 S Church St', 'Murfreesboro', '37127'))
rec = toots("Toot's Smyrna", '301 Sam Ridley Pkwy W', 'Smyrna', '37167')
rec['lead'] = "Toot's Smyrna (executor, from toots.com)"
out['added'].append(rec); by[rec['lead']] = rec

# Hickory Falls (Smyrna): its own site (hickoryfallsrestaurant.com; the SSL mismatch is the host's shared certificate,
# read with curl -k) says "After 21 years of serving Smyrna ... Hickory Falls closed for business on December 26, 2025".
na['Hickory Falls Wood-Fired Grille & Bar'].update({'reason': 'closed / moved', 'url': 'https://hickoryfallsrestaurant.com/',
    'detail': "fix39 executor: the venue's own site: 'Hickory Falls closed for business on December 26, 2025' (gift-card refunds "
              'ended September 1, 2026).'})
# BJ's (Murfreesboro): bjsrestaurants.com 403s the fetch tool but not curl. The location page's happy-hour block is the
# chain's "happy-hour-all-location" fragment: $4 domestic bottles, $5 BJ's beers, "See your location for more details",
# with no days or times. Stays "no happy hour found".
na["BJ's Restaurant & Brewhouse"]['detail'] = (
    "fix39 executor: the Murfreesboro location page (read with curl) carries only the chain's all-locations happy-hour block "
    "($4 domestic bottles, $5 BJ's beers, 'See your location for more details'), with no days or times.")
# Bar Louie (Murfreesboro): its location page (locations.barlouie.com/tn/murfreesboro/340), read with curl: "Happy Hour
# times may vary by location. Contact your local Bar Louie to receive Happy Hour times." No times posted.
na['Bar Louie']['detail'] = ("fix39 executor: the location page (2615 Medical Center Pkwy) says 'Happy Hour times may vary by "
                             "location. Contact your local Bar Louie to receive Happy Hour times.' No times posted.")
na['Bar Louie']['url'] = 'https://locations.barlouie.com/tn/murfreesboro/340'

# Champy's: the researchers named both "Champy's Famous Fried Chicken" (one with "(Murfreesboro)"), which the Day Grid
# truncates to the same "Champy's Famous Fried Chic..." (seen in the fix39 screenshots). Their Google listings are
# "Champy's Murfreesboro" and "Champy's Smyrna"; those names keep them apart.
by["Champy's Murfreesboro"]['name'] = "Champy's Murfreesboro"
by["Champy's Smyrna"]['name'] = "Champy's Smyrna"

# S5 note (spot check round 1): both Champy's location pages are undated, so med, not high (brief confidence rule; fix33
# did the same for Mere Bulles). Their linked menu PDFs (8.12.26) are food menus, read on the Mac in S4b.
for k in ("Champy's Murfreesboro", "Champy's Smyrna"):
    for w in by[k]['windows']:
        w['confidence'] = 'med'

# Chrome page reads (chrome-pages.json): Red Robin's location page, The Boulevard's site and Cinco De Mayo's Smyrna page,
# which block the fetch tools and curl. Applied below once read.
CP = os.path.join(H, 'chrome-pages.json')
if os.path.exists(CP):
    exec(open(os.path.join(H, 'combine_chrome_pages.py')).read())

json.dump(out, open(os.path.join(H, '..', 'research-rutherford.json'), 'w'), indent=1, ensure_ascii=False)
print('added %d, not added %d' % (len(out['added']), len(out['not_added'])))
print('added: ' + '; '.join(v['name'] for v in out['added']))
for l in log:
    print(' ', l)
