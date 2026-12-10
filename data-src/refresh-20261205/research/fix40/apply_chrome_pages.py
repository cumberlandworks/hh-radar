# fix40: exec'd by combine_fix40.py for each zone, after fixes_<zone>.py. The Chrome page reads (chrome-pages.json,
# one Sonnet agent in TJ's Chrome, BRIEF-hours-chrome.md's rules): pages that the fetch tools and curl can't read.
_cp = json.load(open(cp))

if zone == 'southeast':
    # The Cheesecake Factory Opry Mills: its happy-hour menu page (menu.thecheesecakefactory.com/tn/opry-mills-220/
    # happy-hour/) is script-built; Chrome rendered it: "Monday - Friday 4:00 p.m. - 6:00 p.m. in Our Bar", 13 appetizers
    # and the Happy Hour Burger at $10.95, 11 small plates at $9.95, five specialty cocktails plus select well drinks and
    # wines by the glass at $8.50, select drafts $4.95, select bottles $3.95. Undated: med (as fix33's Franklin record,
    # whose deals are written the same grouped way).
    r = _cp['The Cheesecake Factory Opry Mills']
    v = by['The Cheesecake Factory (Opry Mills)']
    w = v['windows'][0]
    w['deals'] = [
        {'type': 'food', 'desc': '$10.95 appetizers: sliders, avocado or Tex Mex eggrolls, pot stickers, calamari, nachos and more, or the Happy Hour Burger', 'price': 10.95},
        {'type': 'food', 'desc': '$9.95 small plates: street corn, taquitos, stuffed mushrooms, crab bites and more', 'price': 9.95},
        {'type': 'drink', 'desc': '$8.50 specialty cocktails: mojito, Long Island, margarita and more', 'price': 8.5},
        {'type': 'drink', 'desc': '$8.50 select well drinks and wines by the glass', 'price': 8.5},
        {'type': 'drink', 'desc': '$4.95 select draft beers', 'price': 4.95},
        {'type': 'drink', 'desc': '$3.95 select bottled beers', 'price': 3.95},
    ]
    w['sources'].append(src(r['url']))
    w['corroborated'] = True
    w['notes'] = 'In the bar.'
    w['research_notes'] = ("Location page: Happy Hour Mon-Fri 4:00-6:00 PM in the bar area. fix40: the location's happy-hour menu page "
        "(script-built) read in TJ's Chrome: 'Monday - Friday 4:00 p.m. - 6:00 p.m. in Our Bar'; 13 appetizers and the Happy Hour "
        "Burger $10.95, 11 small plates $9.95, specialty cocktails, select well drinks and wines by the glass $8.50, select drafts "
        "$4.95, select bottles $3.95. Undated pages, so med.")

    # Cheba Hut: there is no Opry Mills hut (the lead came from a Donelson bar list). The chain's shop finder gives one
    # Nashville hut, Nashville-Donelson, 329 Donelson Pike, Ste 103, 37214 (Donelson & Opry Mills by its ZIP). Its own
    # page, rendered in Chrome (the site answers the fetch tools and curl with HTTP 429): "Happy Hour: 3 - 6PM Monday
    # through Friday" (also its FAQ), craft beer on tap, no prices. Times but no deals stay (TJ, 2026-11-03). Undated: med.
    r = _cp['Cheba Hut Toasted Subs']
    undrop('Cheba Hut Toasted Subs', {
        'name': 'Cheba Hut Donelson', 'city': 'Nashville', 'neighborhood': 'Donelson & Opry Mills',
        'address': '329 Donelson Pike, Ste 103', 'zip': '37214', 'official_site': r['url'], 'status': 'open',
        # Hours: the hut's own page ("Shop Details", read in Chrome): Mon-Thu 11AM-10PM, Fri-Sat 11AM-11PM, Sun 11AM-9PM.
        # Its Google listing closes an hour earlier Mon-Fri; the venue's own hours win (brief step 5), med for the mismatch.
        'hours': {'MON': [['11:00', '22:00']], 'TUE': [['11:00', '22:00']], 'WED': [['11:00', '22:00']], 'THU': [['11:00', '22:00']],
                  'FRI': [['11:00', '23:00']], 'SAT': [['11:00', '23:00']], 'SUN': [['11:00', '21:00']]},
        'hours_confidence': 'med', 'hours_source': 'researched %s (med confidence): %s' % (D, r['url']),
        'hours_notes': "Google's listing (2026-12-10) closes an hour earlier Mon-Fri (9pm Mon-Thu, 10pm Fri).",
        'windows': [{'days': ['MON', 'TUE', 'WED', 'THU', 'FRI'], 'start': '15:00', 'end': '18:00', 'area': None,
                     'kind': 'happy_hour', 'deals': [], 'sources': [src(r['url'])], 'last_verified': D,
                     'corroborated': False, 'confidence': 'med', 'notes': 'Deals not posted.',
                     'research_notes': ("fix40: the hut's own page (chebahut.com, HTTP 429 to the fetch tools and curl) read in TJ's "
                         "Chrome: 'Happy Hour: 3 - 6PM Monday through Friday' in its Bar Scene block and FAQ, local craft beers on "
                         "tap, no prices. The shop finder lists no Opry Mills hut; this is the one Nashville hut. Undated, so med.")}]})

    # Nashville Palace: the researcher's "closed / moved" rested on its domain redirecting to a for-sale page. The closure
    # check found it open (Google listing open, no banner; 2026 shows on ticket listings), and nothing shows a happy hour
    # (its own site is gone; a search on 2026-12-10 found none).
    na['Nashville Palace'].update({'reason': 'no happy hour found', 'url': 'https://www.theinfatuation.com/nashville/reviews/nashville-palace',
        'detail': ("fix40: not closed (Google listing open with no banner, 2026 shows listed; the closure check). Its own domain "
                   "redirects to a for-sale page, and no source shows a happy hour.")})

if zone == 'sumner':
    r = _cp["Sam's Sports Grill"]
    na["Sam's Sports Grill"].update({'url': r['url'], 'detail': (
        "fix40 executor (Chrome): samssportsgrill.com redirects to samsplace.net (Sam's Place at Indian Lake); the Hendersonville "
        'specials page (dated cards, Dec 2026) lists a $9.95 weekday lunch menu and promotions, no happy hour.')})
    r = _cp['The Chop House']
    na['The Chop House'].update({'url': r['url'], 'detail': (
        "fix40 executor (Chrome): the OpenTable page loaded and shows no happy hour; the restaurant's own Hendersonville page "
        '(200 N Anderson Lane) shows none either. The search excerpt the researcher declined is not borne out.')})
