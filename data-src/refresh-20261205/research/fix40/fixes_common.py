# fix40: builders shared by fixes_<zone>.py (exec'd by combine_fix40.py before the zone's fixes; `src`, `D`, `WEEK` in
# scope). Each builds one location's record from a chain's ONE page for every location (the runbook's Toot's rule):
# every location the site lists in this run's towns gets the windows, including one that wasn't a lead.
import json as _json

# ---- Jonathan's Grille ----
# jonathansgrille.com/daily-specials, read with curl on the Mac (2026-12-10): one specials page for every location,
# with the drink deals marked "*TN LOCATIONS" (and an AL variant). The locations page lists Mt. Juliet (613 S Mt. Juliet
# Rd), Gallatin (224 Maharris Drive) and Hendersonville (307 Indian Lake Boulevard), with no ZIPs; Lebanon (100 Barton
# Village Blvd) is "COMING SOON!". The header gives one set of hours for every location: Sun-Thu 11AM-12AM, Fri-Sat
# 11AM-1AM. The windows follow fix33's Jonathan's Grille (Franklin): Tuesday's "HAPPY HOUR ALL DAY" stays a happy hour
# from the 11:00 opening to the posted 10pm; Wednesday's 4-7 items sit under "LADIES NIGHT", so they are a special;
# "LATE NIGHT HAPPY HOUR ... 10 PM - close" is a happy hour, as the page now calls it. Undated pages: med.
JG_SPEC = 'https://www.jonathansgrille.com/daily-specials'
JG_LOC = 'https://www.jonathansgrille.com/locations'
JG_RN = ("fix40 executor: read jonathansgrille.com/daily-specials with curl (2026-12-10): one specials page for every "
         "location, drink deals marked '*TN LOCATIONS'. The locations page lists %s. Undated pages, so med.")


def jonathans(name, address, city, zp, loc_text):
    rn = JG_RN % loc_text
    S = lambda: [src(JG_SPEC), src(JG_LOC)]
    W = lambda days, a, b, kind, deals, notes: {'days': days, 'start': a, 'end': b, 'area': None, 'kind': kind,
        'deals': deals, 'sources': S(), 'last_verified': D, 'corroborated': False, 'confidence': 'med', 'notes': notes,
        'research_notes': rn}
    hrs = {d: [['11:00', '00:00']] for d in ('SUN', 'MON', 'TUE', 'WED', 'THU')}
    hrs.update({d: [['11:00', '01:00']] for d in ('FRI', 'SAT')})
    return {'name': name, 'city': city, 'neighborhood': city, 'address': address, 'zip': zp,
            'official_site': 'https://www.jonathansgrille.com/', 'status': 'open', 'hours': hrs, 'hours_confidence': 'med',
            'hours_source': 'researched %s (med confidence): %s' % (D, JG_LOC),
            'hours_notes': 'The site posts one set of hours for every location.',
            'windows': [
                W(['MON', 'WED', 'THU', 'FRI', 'SAT'], '15:00', '19:00', 'happy_hour',
                  [{'type': 'drink', 'desc': '2-for-1 beers, double-pour house wine and single-liquor drinks', 'price': None}],
                  'Chain-wide Tennessee pricing. Beers of the month are also 2-for-1 all day (not Tuesday).'),
                W(['MON', 'WED', 'THU', 'FRI'], '15:00', '18:00', 'happy_hour',
                  [{'type': 'food', 'desc': '$8 select appetizers', 'price': 8}],
                  'Chain-wide pricing, all locations.'),
                W(['TUE'], '11:00', '22:00', 'happy_hour',
                  [{'type': 'drink', 'desc': '2-for-1 beers, double-pour house wine and single-liquor drinks until 10pm', 'price': None},
                   {'type': 'food', 'desc': 'Buy 1 medium pizza, get 1 free', 'price': None}],
                  'Happy hour all day: from the 11:00 opening to 10pm as posted. Chain-wide Tennessee pricing.'),
                W(['WED'], '16:00', '19:00', 'special',
                  [{'type': 'drink', 'desc': '$8 select wine and martinis', 'price': 8},
                   {'type': 'food', 'desc': '$8 chicken tacos, margherita flatbread, fried pickles or chicken quesadillas', 'price': 8}],
                  'Ladies Night.'),
                W(['SUN'], '11:00', '22:00', 'special',
                  [{'type': 'drink', 'desc': 'Half-price select bottles of wine', 'price': None}],
                  'Until 10pm, from the 11:00 opening.'),
                W(WEEK[:], '22:00', 'close', 'happy_hour',
                  [{'type': 'drink', 'desc': '2-for-1 beers, all drafts and bottles', 'price': None},
                   {'type': 'food', 'desc': '$8 spinach dip, queso, fried pickles, pepperoni pizza rolls or margherita flatbread', 'price': 8},
                   {'type': 'food', 'desc': '$8 12" one-topping pizza', 'price': 8}],
                  'Late Night Happy Hour, 10pm to close every day. Chain-wide Tennessee pricing for the beer.'),
            ]}


# ---- M.L. Rose ----
# mlrose.com/specials (one page for every location; its location list names Mt. Juliet and Gallatin) and each
# location's own page (mlrose.com/mt-juliet/, /gallatin/), read with curl (2026-12-10): "Neighbor Hour Mon, Tue, Wed
# 3pm - 6pm"; "2-for-1 on Select Drinks Thursdays ALL DAY"; "Weekend Brunch Saturday & Sunday Until 2pm" (specials page:
# 2-for-1 mimosas and Bloody Marys). Same windows as fix39's M.L. Rose (Murfreesboro) and the Melrose record. The Mt.
# Juliet researcher saw the location's Toast page only and called it "no happy hour found". Undated pages: med.
ML_SPEC = 'https://mlrose.com/specials/'
ML_NH = [{'type': 'drink', 'desc': '2-for-1 beer, wine, and wells', 'price': None},
         {'type': 'food', 'desc': 'Half-price classic cheeseburgers (no modifications)', 'price': None},
         {'type': 'food', 'desc': 'Half-price chicken tenders', 'price': None}]


def mlrose(name, address, city, zp, page, hours):
    rn = ("fix40 executor: read %s and mlrose.com/specials with curl (2026-12-10): 'Neighbor Hour Mon, Tue, Wed 3pm - 6pm' "
          "(2-for-1 beer, wine and wells; half-price classic cheeseburgers and chicken tenders), '2-for-1 on Select Drinks "
          "Thursdays ALL DAY', 'Weekend Brunch Saturday & Sunday Until 2pm' (2-for-1 mimosas and Bloody Marys). The specials "
          "page is one page for every location and lists %s. Undated pages, so med." % (page, city))
    W = lambda days, a, b, kind, deals, notes, srcs: {'days': days, 'start': a, 'end': b, 'area': None, 'kind': kind,
        'deals': deals, 'sources': srcs, 'last_verified': D, 'corroborated': len(srcs) > 1, 'confidence': 'med',
        'notes': notes, 'research_notes': rn}
    return {'name': name, 'city': city, 'neighborhood': city, 'address': address, 'zip': zp, 'official_site': page,
            'status': 'open', 'hours': hours, 'hours_confidence': 'high',
            'hours_source': 'researched %s (high confidence): %s' % (D, page),
            'windows': [
                W(['MON', 'TUE', 'WED'], '15:00', '18:00', 'happy_hour', [dict(x) for x in ML_NH],
                  'Called Neighbor Hour.', [src(page), src(ML_SPEC)]),
                W(['THU'], '11:00', 'close', 'special',
                  [{'type': 'drink', 'desc': '2-for-1 select drinks: draft beer, margaritas, zero-proof drinks, cocktails, wine', 'price': None}],
                  'All day: from the 11:00 opening.', [src(page), src(ML_SPEC)]),
                W(['SAT', 'SUN'], '10:00', '14:00', 'special',
                  [{'type': 'drink', 'desc': '2-for-1 mimosas and Bloody Marys', 'price': None}],
                  'Weekend brunch, from the 10:00 opening until 2pm.', [src(page), src(ML_SPEC)]),
            ]}


def med_undated(rec, why):
    """An undated venue page is med, not high (brief confidence rule; fix39 did this for Champy's)."""
    for w in rec['windows']:
        if w.get('confidence') == 'high':
            w['confidence'] = 'med'
            w['research_notes'] = ((w.get('research_notes') or '') + ' fix40 executor: ' + why).strip()
