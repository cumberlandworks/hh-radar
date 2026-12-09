#!/usr/bin/env python3
"""fix37 C2: split venues.json into the six re-check groups (BRIEF-recheck.md), one input file each.

Usage: python3 make_recheck_inputs.py <venues file> <out folder>

Groups (split by zone, at most 6 agents): gulch-nv, gulch-ik+outer, downtown, franklin, east+north, south+west.
Every window goes in with its index, its sources and which one to open first. inKind venues with no windows
(verified_no_hh) go in as `no_hh` items: one look at the venue's own site for a happy hour that started since.
Venues on refresh-watchlist.md carry a `watch` line with the item to settle.
"""
import json, os, sys, urllib.parse

GROUPS = [
    ('g1-gulch-nv', lambda v: v['zone'] == 'gulch' and not v['inkind']),
    ('g2-gulch-ik-outer', lambda v: (v['zone'] == 'gulch' and v['inkind']) or v['zone'] == 'outer'),
    ('g3-downtown', lambda v: v['zone'] == 'downtown'),
    ('g4-franklin', lambda v: v['zone'] == 'franklin'),
    ('g5-east-north', lambda v: v['zone'] in ('east', 'north')),
    ('g6-south-west', lambda v: v['zone'] in ('south', 'west')),
]
GUIDES = {'nashvilleguru.com', 'do615.com', 'thelocalround.com', 'opentable.com', 'opentable.de', 'yelp.com',
          'google.com', 'nashvillescene.com', 'visitmusiccity.com', 'fsrmagazine.com', 'nashvillelifestyles.com',
          'plamedia.com', 'newschannel5.com', 'totalhappyhour.com', 'factoryatfranklin.com', 'event.marriott.com'}
SOCIAL = {'instagram.com', 'facebook.com', 'tiktok.com', 'x.com', 'twitter.com'}

WATCH = {
    'nv-nobles-kitchen-and-beer-hall-east-974': 'Week-specific post (watchlist). Its posted_week is Nov 3-9. Read the schedule posted for the CURRENT week and report every window as posted now, with the week it is posted for (from/to dates).',
    'nv-germantown-pub-708': 'Week-specific post (watchlist). Its posted_week is Nov 3-9. Read the schedule posted for the CURRENT week and report every window as posted now, with the week it is posted for.',
    'nv-streetcar-taps-and-garden-germantown-1325': 'Dated-days specials page (watchlist; happy hour listed only for dated days Nov 3-6 and Nov 9). Read the page as it stands now: which dated days show happy hour, and the times.',
    'nv-lyra-935': 'Pre-2026 menu (watchlist): prices came from the Spring 2025 happy-hour PDF. Look for a 2026 happy-hour menu on the venue site or socials. If only the 2025 PDF exists, say so.',
    'nv-answer-132': 'Pre-2026 menu (watchlist: "HH Menu 2020 to Print" PDF) AND hours mismatch (happy hour MON-SAT 16:15-18:00 vs posted opening 16:30). Look for a newer happy-hour menu, and re-read the posted opening hours and the happy-hour times together.',
    'nv-miel-restaurant-343': 'Hours mismatch (watchlist): happy hour TUE-FRI 16:30-18:00 vs posted hours TUE-THU 17:30-21:00, FRI-SAT 17:30-22:00. Re-read the opening hours and the happy-hour times together from the venue site.',
    'nv-prime-proper-1000': 'Hours mismatch (watchlist): happy hour daily 16:00-close (Nashville Guru) covers every open hour (Sun-Thu 17:00-22:00, Fri-Sat 16:30-23:00). Re-read the opening hours and the happy-hour times together; look hard for the venue\'s own happy-hour page.',
    'nv-tailor-620': 'Hours mismatch (watchlist): happy hour THU-SUN 16:30-close (Nashville Guru) covers every open hour (THU-SUN 16:30-22:00). Re-read the opening hours and the happy-hour times together; look for the venue\'s own source.',
    'ik-9475': 'Hours mismatch (watchlist): windows come from the Google listing\'s "Happy hours" rows; venue site is brugadabar.com. Look for a happy hour on the venue\'s own site or socials and re-read its opening hours there.',
    'nv-silo-920': 'Guide-only (watchlist): the venue site https://www.silogulch.com/ now loads (seen 2026-11-04: "HAPPY HOUR 2PM - 6PM DAILY"). Re-check both windows against the venue site and give it as venue_source when it shows the window.',
    'nv-coa-nashville-920': 'Guide-only (watchlist): the venue site https://www.coagulch.com/ now loads (seen 2026-11-04: "Golden Hour" Mon-Thu 4PM-6PM with prices). Re-check the window against the venue site and give it as venue_source.',
    'ik-11135': 'Near miss (watchlist): the menus page shows the happy hour only as an image; days, times and prices were carried over from 2026-09-05. Try to read it (the page text, an image alt, a PDF, or socials).',
    'nv-mojos-tacos-230': 'Near miss (watchlist): the home page "Happy Hour Monday-Friday 3-6" names no location (Mojo\'s also has East Nashville). Check whether the Factory location is named anywhere.',
    'nv-sportsmans-grille-1640': 'Near miss (watchlist): "Happy Hour (2-6 PM daily)" sits under "Locations in Brentwood & Nashville"; the Brentwood menu PDF (May 2025) has no happy-hour page. Look for a Brentwood-specific statement.',
    'ik-12065': 'Had a short temporary closure Oct 26-28 after a "permanent closure" announcement was walked back (WSMV 2026-10-23). Note whether it is operating now (dated 2026 activity).',
}


def dom(u):
    return urllib.parse.urlparse(u).netloc.lower().replace('www.', '')


def kind_of(s, site_dom):
    if isinstance(s, dict) and s.get('kind'):
        return s['kind']
    u = s if isinstance(s, str) else s['url']
    d = dom(u)
    if site_dom and (d == site_dom or d.endswith('.' + site_dom) or site_dom.endswith('.' + d)):
        return 'venue'
    if any(d == g or d.endswith('.' + g) for g in SOCIAL):
        return 'social'
    if any(d == g or d.endswith('.' + g) for g in GUIDES):
        return 'guide'
    return 'venue?'  # another domain (a hotel or district page, a menu host): treat as the venue's


def main():
    src, out = sys.argv[1:3]
    data = json.load(open(src))
    os.makedirs(out, exist_ok=True)
    summary = []
    for name, pick in GROUPS:
        items = []
        for v in data['venues']:
            if not pick(v):
                continue
            site_dom = dom(v.get('official_site') or '')
            hs = v.get('hours_source') or ''
            own_hours = None
            for tok in hs.split():
                if tok.startswith('http') and site_dom and site_dom in dom(tok):
                    own_hours = tok.rstrip(').,;')
            it = {'id': v['id'], 'name': v['name'], 'inkind': v['inkind'], 'address': v['address'], 'city': v['city'],
                  'zip': v['zip'], 'official_site': v.get('official_site'), 'hours': v.get('hours'),
                  'hours_source': hs, 'recheck_hours_from': own_hours, 'windows': []}
            if v.get('temp_closed'):
                it['temp_closed'] = v['temp_closed']
            for i, w in enumerate(v['windows']):
                srcs = []
                for s in w.get('sources', []):
                    srcs.append({'url': s if isinstance(s, str) else s['url'], 'kind': kind_of(s, site_dom)})
                first = next((s['url'] for s in srcs if s['kind'] in ('venue', 'social', 'venue?')), None)
                guide_only = first is None
                if guide_only and srcs:
                    first = srcs[0]['url']
                ww = {'index': i, 'kind': w['kind'], 'days': w['days'], 'start': w['start'], 'end': w['end'],
                      'area': w.get('area'), 'deals': w.get('deals', []), 'sources': srcs, 'open_first': first,
                      'guide_only': guide_only, 'confidence': w.get('confidence'),
                      'last_verified': w.get('last_verified'), 'notes': w.get('notes')}
                if w.get('posted_week'):
                    ww['posted_week'] = w['posted_week']
                it['windows'].append(ww)
            if v['inkind'] and not v['windows']:
                it['no_hh'] = True
            if v['id'] in WATCH:
                it['watch'] = WATCH[v['id']]
            items.append(it)
        json.dump({'group': name, 'venues': items}, open(os.path.join(out, name + '.json'), 'w'), indent=1,
                  ensure_ascii=False)
        summary.append((name, len(items), sum(len(i['windows']) for i in items), sum(1 for i in items if i.get('no_hh')),
                        sum(1 for i in items for w in i['windows'] if w['guide_only']),
                        sum(1 for i in items if i['recheck_hours_from'])))
    for s in summary:
        print('%-20s venues %3d  windows %3d  no_hh %2d  guide_only %2d  own-site hours %3d' % s)
    print('total', [sum(x[k] for x in summary) for k in range(1, 6)])
    missing = set(WATCH) - {i['id'] for n, _ in GROUPS for i in json.load(open(os.path.join(out, n + '.json')))['venues']}
    if missing:
        sys.exit('watch ids not found: %s' % missing)


if __name__ == '__main__':
    main()
