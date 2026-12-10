# fix39: exec'd by combine_rutherford.py once chrome-pages.json exists (the S2 Chrome agent's Part B reads, plus its
# Google hours for Cedar Glade Brews). Shares combine_rutherford.py's names (out, by, na, src, drop, undrop, D, WEEK).

# Red Robin (Murfreesboro): its location page returns {"message":"Forbidden"} in TJ's Chrome too (two tries), and to
# WebFetch and curl. The researcher's weekday 3-6pm came from search-engine extracts of that page, not the page (the
# fix33 Corner Pub lesson: a search excerpt is not the page). redrobin.com's own Murfreesboro page shows no happy hour,
# and the chain's happy-hour page names no state. No venue source read: not added.
drop('Red Robin', 'no happy hour found', 'https://locations.redrobin.com/tn/murfreesboro/702/',
     'fix39 executor: the location page is Forbidden to WebFetch, curl and Chrome; the weekday 3-6pm was only in search '
     "extracts of it. redrobin.com's Murfreesboro page shows no happy hour; the chain page names no state.")

# The Boulevard Bar and Grill: read in Chrome (no Cloudflare check). Home page: no happy hour. Specials page
# (/specials-2): lunch specials 11-2, Wednesday Italian night (1/2 off wine bottles from 6pm), and a weekend poster
# (alt text "Happy Hour promotional poster"): half off champagne bottles and $5.50 32 oz bloody marys "til 2pm",
# $3.75 domestic bottles "all day", Saturday and Sunday. No happy-hour times on any page. Stays not added; reason
# corrected from the 2017 guide to what the venue's own page shows.
na['The Boulevard Bar and Grill'].update({'reason': 'no happy hour found', 'url': 'https://boulevardmurfreesboro.com/specials-2',
    'detail': "fix39 executor (Chrome): the venue's site posts lunch specials, Wednesday Italian night and a weekend poster "
              "(champagne and bloody marys until 2pm, domestic bottles all day), but no happy-hour times. The only times are a 2017 "
              'Murfreesboro Pulse post.'})

# Cinco De Mayo Mexican Restaurant (Smyrna): read in Chrome. The Locations page lists Smyrna (820 Expo Drive, "Now
# Open!") with a "Daily Happy Hour" link that opens /drink-specials-low/, whose image is "Drink Specials #1" (uploaded
# 2024/05; read on the Mac in research/rutherford/pdf/cinco-drink-specials-1.jpg, and by the Chrome agent word for word).
# "Friday after 8pm: Regular Margaritas $4.99, All 16 oz. Draft Beers $3.99 ... Happy hours until 10 p.m." is a happy
# hour (Fri 20:00-22:00). The other days are each "all day" (TJ's all-day rule, fix32: an everyday menu the venue calls
# "all day" is a special), until 10pm, from the 11:00 opening. A pre-2026 image menu: low (brief step 14).
# Hours: the Locations page's "Hours - all locations" table; Google's listing for 820 Expo Dr agrees.
CIMG = 'https://www.cincodemayomexicanrestaurant.com/drink-specials-low/'
CNOTE = "Deals from the venue's May 2024 drink-specials flyer, still linked from its Smyrna listing as Daily Happy Hour."
CRN = ("fix39: the executor read the flyer image the Smyrna 'Daily Happy Hour' link opens (drink-specials-low, 'Drink Specials #1', "
       "uploaded 2024/05) on the Mac, and the Chrome agent read it word for word: 'Friday after 8pm - Regular Margaritas $4.99 - All "
       "16 oz. Draft Beers $3.99', 'Happy hours until 10 p.m.'; the other days are 'all day'. A pre-2026 menu, so low.")


def cwin(days, start, end, kind, deals, extra=''):
    return {'days': days, 'start': start, 'end': end, 'area': None, 'kind': kind, 'deals': deals,
            'sources': [src(CIMG)], 'last_verified': D, 'corroborated': False, 'confidence': 'low',
            'notes': (extra + ' ' if extra else '') + CNOTE, 'research_notes': CRN}


ALLDAY = 'All day until 10pm: from the 11:00 opening.'
cinco = {
    'name': 'Cinco De Mayo Mexican Restaurant (Smyrna)', 'city': 'Smyrna', 'neighborhood': 'Smyrna',
    'address': '820 Expo Dr', 'zip': '37167', 'official_site': 'https://www.cincodemayomexicanrestaurant.com/',
    'status': 'open',
    'hours': {'MON': [['11:00', '22:00']], 'TUE': [['11:00', '22:00']], 'WED': [['11:00', '22:00']], 'THU': [['11:00', '22:00']],
              'FRI': [['11:00', '23:00']], 'SAT': [['11:00', '22:30']], 'SUN': [['11:00', '22:00']]},
    'hours_confidence': 'high',
    'hours_source': 'researched %s (high confidence): https://www.cincodemayomexicanrestaurant.com/' % D,
    'hours_notes': "The site's one hours table for all locations; Google's listing for 820 Expo Dr agrees.",
    'windows': [
        cwin(['FRI'], '20:00', '22:00', 'happy_hour', [
            {'type': 'drink', 'desc': '$4.99 regular margaritas', 'price': 4.99},
            {'type': 'drink', 'desc': '$3.99 16 oz draft beers', 'price': 3.99}], 'Friday after 8pm, until 10pm.'),
        cwin(['MON', 'TUE', 'SUN'], '11:00', '22:00', 'special', [
            {'type': 'drink', 'desc': '$3.99 regular margaritas', 'price': 3.99},
            {'type': 'drink', 'desc': '$14.99 pitcher of regular margaritas', 'price': 14.99},
            {'type': 'drink', 'desc': '$4.99 32 oz domestic drafts', 'price': 4.99}], ALLDAY),
        cwin(['WED'], '11:00', '22:00', 'special', [
            {'type': 'drink', 'desc': '$2.50 bottled beer', 'price': 2.5},
            {'type': 'drink', 'desc': '$3.99 well tequila', 'price': 3.99},
            {'type': 'drink', 'desc': '2-for-1 regular margaritas for ladies', 'price': None}], ALLDAY),
        cwin(['THU'], '11:00', '22:00', 'special', [
            {'type': 'drink', 'desc': '$10.99 beer pitchers', 'price': 10.99},
            {'type': 'drink', 'desc': '$4.50 well drinks', 'price': 4.5}], ALLDAY),
        cwin(['SAT'], '11:00', '22:00', 'special', [
            {'type': 'drink', 'desc': '$16.99 pitcher of regular margaritas', 'price': 16.99},
            {'type': 'drink', 'desc': '$3.99 glass of sangria', 'price': 3.99}], ALLDAY),
    ]}
undrop('Cinco De Mayo Mexican Restaurant - Smyrna', cinco)

# Cedar Glade Brews: the researcher's hours (low: the site shows two lists) equal Google's listing read in Chrome, day
# for day (Mon closed, Tue-Thu 2-9, Fri 2-11, Sat 11-11, Sun 11-8). Med, with the note.
cg = by['Cedar Glade Brews']
cg['hours_confidence'] = 'med'
cg['hours_notes'] = "The site shows two hours lists; this one matches Google's listing (Chrome, 2026-12-10)."
