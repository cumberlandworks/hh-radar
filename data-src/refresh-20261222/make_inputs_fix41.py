#!/usr/bin/env python3
"""fix41 C2/C3/C4/C5 inputs: the seeded drift sample, the watchlist venues, the closure lists, the top-40 holiday list.

Usage: python3 make_inputs_fix41.py <venues file> <research folder>

Drift sample (C3): 60 windows, seed 41, stratified: 5 per research zone (11), +1 for the 5 zones with the most windows;
inside a zone, inKind windows get their share of that zone's windows (rounded). Drawn from ALL windows, watchlist
ones included. A sampled venue that is also on the watchlist is researched once, in its watch group.
"""
import collections, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'refresh-20261205'))
from make_recheck_inputs import dom, kind_of  # noqa: E402
SEED = 41
WEEKLY = 'Week-specific post (watchlist). Read the schedule posted for the CURRENT week (the week holding Dec 22, 2026) and report every window as posted now, with posted_week_now (the from/to dates it is posted for). If the newest post is older, give its dates.'
STALE = 'Pre-2026 menu (watchlist). Look for a newer happy-hour menu or page on the venue site; if the old one is still the only one, say so.'
COULD = "Couldn't be re-checked on 2026-12-08 (watchlist). Try the venue's site (happy hour, menu, specials pages) and search extracts of its socials. Say same / changed / gone only from a page you read."
LOW = 'Low confidence on the watchlist: %s. See whether the venue now settles it.'
HRS = 'Hours not re-checked on 2026-12-08 because the site refused the fetch tools. Re-read the opening hours from the venue site for every day.'
WATCH = {
 'nv-nobles-kitchen-and-beer-hall-east-974': WEEKLY, 'nv-germantown-pub-708': WEEKLY, 'ik-20004': WEEKLY,
 'nv-streetcar-taps-and-garden-germantown-1325': WEEKLY + ' It lists dated days: say which show a happy hour.',
 'nv-memories-bar-and-grill-574': WEEKLY, 'nv-boro-bourbon-and-brews-124': WEEKLY, 'nv-barrel-house-restaurant-and-bar-3950': WEEKLY,
 'nv-parthenon-grille-1962': WEEKLY + ' Its posts were Oct 18 and Oct 21, 2026: is there a NEWER post? Also hours mismatch: Sunday happy hour 15:00-21:00 vs home page Sunday 10am-8pm.',
 'nv-lyra-935': STALE, 'nv-answer-132': STALE, 'nv-toots-west-4213': STALE, 'nv-toots-broad-street-860': STALE,
 'nv-toots-south-2992': STALE, 'nv-toots-smyrna-301': STALE, 'nv-cinco-de-mayo-mexican-restaurant-smyrna-820': STALE,
 'nv-tailor-620': 'Hours mismatch (watchlist): happy hour THU-SUN 16:30-close (Nashville Guru only) covers every open hour. Look for the venue\'s own source and re-read its hours.',
 'ik-9475': 'Hours mismatch (watchlist): windows come from Google\'s "Happy hours" rows. Look for a happy hour on the venue\'s own site; re-read its hours. (Kept as TJ ruled unless the venue contradicts it.)',
 'ik-9357': 'Hours mismatch (watchlist): bar happy hour daily 16:30-18:00 vs opening 17:00. Re-read both from the venue site.',
 'nv-silo-920': 'Low window (watchlist): daily 22:00-23:00 comes from a homepage flyer image; the site text closes at 22:00 most nights. Re-read the hours and any late happy hour.',
 'nv-cheba-hut-donelson-329': 'Hours mismatch (watchlist): the hut page vs Google differ by an hour Mon-Fri. Re-read the hut page.',
 'ik-14558': COULD, 'ik-14947': COULD, 'ik-18632': COULD, 'ik-13745': COULD, 'nv-ramones-oyster-bar-and-citrus-club-625': COULD,
 'ik-14440': COULD, 'ik-17384': COULD,
 'nv-weho-provisions-co-601': 'Temporarily closed since 2026-12-07 (watchlist). Is there a reopening date, or a permanent closure?',
 'ik-14442': 'Closed for the season since 2026-12-08 (watchlist). Is there a reopening date?',
 'nv-mojos-tacos-230': 'Near miss (watchlist): does the site tie "Happy Hour Monday-Friday 3-6" to the Franklin (Factory, 230 Franklin Rd) location?',
 'nv-sportsmans-grille-1640': 'Near miss (watchlist): is "Happy Hour (2-6 PM daily)" tied to the Brentwood location anywhere?',
 'ik-11135': 'Near miss (watchlist): the menu image gives no days. Does the site state the days?',
 'nv-turkey-and-the-wolf-icehouse-800': 'Watchlist: official_site is the New Orleans shop. Find the Nashville Icehouse\'s own site or page, if there is one.',
 'ik-12184': 'Watchlist: only a 2023 press article supports the window. Look for it on the venue\'s own site.',
 'ik-18564': 'Watchlist: only a media article supports the window. Look for it on the venue\'s own site.',
 'nv-cedar-glade-brews-906': 'Watchlist: the site says both "$2 off all CGB pints Tue-Thu 4-6" and "half priced CGB pints Wed and Thu 4-6". Re-read.',
 'nv-jonathans-grille-7135': 'Watchlist: re-read the chain\'s daily-specials page: the late-night window ("LATE NIGHT HAPPY HOUR"), Ladies Night\'s $8 items. Tuesday "happy hour all day" STAYS a happy hour (TJ).',
 'nv-saltgrass-steak-house-514': 'Watchlist: times but no deals. Are deals posted for this location now?',
}
LOWS = {  # name fragment -> reason
 'JWB': 'the venue posts 5-7pm but no deals', 'Pinewood Social': 'its page says both Mon-Thu and every day',
 'Mr. J': 'the specials page gives no days or times', 'Present Tense': 'times but no days', 'Martha My Dear': 'deals from the venue, times from the guide'}
HRS_NAMES = ['Kayne Prime', 'Moto', 'Saint Anejo', 'Virago', 'Nacho Daddy', 'The Mockingbird', 'The Hampton Social', '360 Bistro',
             'True Food Kitchen', 'Sedona Taphouse', "P.F. Chang"]

def main():
    src, R = sys.argv[1:3]
    data = json.load(open(src)); V = {v['id']: v for v in data['venues']}
    watch = dict(WATCH)
    for k in watch:
        if k not in V: sys.exit('watch id not found ' + k)
    for v in data['venues']:
        for n, why in LOWS.items():
            if v['name'].startswith(n) and any(w.get('confidence') == 'low' for w in v['windows']): watch.setdefault(v['id'], LOW % why)
        if any(v['name'].startswith(n) for n in HRS_NAMES): watch[v['id']] = (watch.get(v['id'], '') + ' ' + HRS).strip()
    # sample
    rng = random.Random(SEED)
    pool = collections.defaultdict(lambda: {True: [], False: []})
    for v in sorted(data['venues'], key=lambda v: v['id']):
        for i, w in enumerate(v['windows']): pool[v['zone']][v['inkind']].append((v['id'], i))
    zones = sorted(pool, key=lambda z: (-sum(map(len, pool[z].values())), z))
    sample = []
    for n, z in enumerate(zones):
        k = 6 if n < 5 else 5
        a, b = pool[z][True], pool[z][False]
        ki = round(k * len(a) / (len(a) + len(b)))
        sample += rng.sample(a, ki) + rng.sample(b, k - ki)
    assert len(sample) == 60 == len(set(sample)), len(sample)
    json.dump({'seed': SEED, 'keys': ['%s#%d' % s for s in sample],
               'by_zone': dict(collections.Counter(V[i]['zone'] for i, _ in sample)),
               'inkind': sum(V[i]['inkind'] for i, _ in sample), 'on_watchlist': sum(i in watch for i, _ in sample)},
              open(R + '/recheck/sample.json', 'w'), indent=1)
    def item(v, idx):
        sd = dom(v.get('official_site') or ''); hs = v.get('hours_source') or ''; own = None
        for tok in hs.split():
            if tok.startswith('http') and sd and sd in dom(tok): own = tok.rstrip(').,;')
        if v['id'] in watch and HRS in watch[v['id']]: own = own or v.get('official_site')
        it = {k: v.get(k) for k in ('id', 'name', 'inkind', 'address', 'city', 'zip', 'official_site', 'hours', 'hours_source')}
        it.update(recheck_hours_from=own, windows=[])
        if v.get('temp_closed'): it['temp_closed'] = v['temp_closed']
        for i in idx:
            w = v['windows'][i]
            ss = [{'url': s if isinstance(s, str) else s['url'], 'kind': kind_of(s, sd)} for s in w.get('sources', [])]
            f = next((s['url'] for s in ss if s['kind'] != 'guide'), None)
            ww = {'index': i, 'sources': ss, 'open_first': f or ss[0]['url'], 'guide_only': f is None}
            ww.update({k: w.get(k) for k in ('kind', 'days', 'start', 'end', 'area', 'deals', 'confidence', 'last_verified', 'notes', 'posted_week', 'verify_reason') if w.get(k) is not None})
            it['windows'].append(ww)
        if v['inkind'] and not v['windows']: it['no_hh'] = True
        if v['id'] in watch: it['watch'] = watch[v['id']]
        return it
    def put(name, items):
        json.dump({'group': name, 'venues': items}, open(R + '/recheck/inputs/%s.json' % name, 'w'), indent=1, ensure_ascii=False)
        print(name, 'venues', len(items), 'windows', sum(len(i['windows']) for i in items))
    by = collections.defaultdict(list)
    for i, n in sample:
        if i not in watch: by[i].append(n)
    ids = [v['id'] for z in zones for v in data['venues'] if v['zone'] == z and v['id'] in by]
    h = (len(ids) + 1) // 2
    put('s1-sample', [item(V[i], sorted(by[i])) for i in ids[:h]]); put('s2-sample', [item(V[i], sorted(by[i])) for i in ids[h:]])
    wids = sorted(watch, key=lambda i: list(watch).index(i)); h = (len(wids) + 1) // 2
    put('w1-watch', [item(V[i], range(len(V[i]['windows']))) for i in wids[:h]]); put('w2-watch', [item(V[i], range(len(V[i]['windows']))) for i in wids[h:]])
    # closure lists
    nv = [v for v in data['venues'] if not v['inkind']]
    dup = {n for n, c in collections.Counter(v['name'] for v in nv).items() if c > 1}
    rows = [{'id': v['id'], 'name': v['name'] + (' [%s]' % v['address'] if v['name'] in dup else ''), 'address': v['address'],
             'city': v['city'], 'hood': v.get('hood'), 'zip': v['zip'], 'official_site': v.get('official_site')} for v in nv]
    for n in range(4):
        part = rows[n * 45:(n + 1) * 45]; json.dump(part, open(R + '/closure/closure-todo-%d.json' % (n + 1), 'w'), indent=1, ensure_ascii=False); print('closure', n + 1, len(part))
    top = sorted(data['venues'], key=lambda v: (-len(v['windows']), v['name']))[:40]
    json.dump([{'id': v['id'], 'name': v['name'], 'address': v['address'], 'city': v['city'], 'windows': len(v['windows'])} for v in top],
              open(R + '/holiday/top40-todo.json', 'w'), indent=1, ensure_ascii=False)
    print('top40 min windows', len(top[-1]['windows'])); print(open(R + '/recheck/sample.json').read()[-330:])
main()
