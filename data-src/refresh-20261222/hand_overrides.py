# fix41: the executor's decisions, run inside make_overrides.py (O, H, V in scope).
EXTRA = []
def up(vid, i, **k):
    O.setdefault((vid, i), {'index': i})
    O[(vid, i)].pop('skip_window', None)
    O[(vid, i)].update(k, index=i)
low = lambda why: {'confidence': 'low', 'verify_reason': why}
med = {'confidence': 'med', 'verify_reason': None}

# TJ's standing calls (block, 2026-12-22): unchanged
for i in (0, 1):
    up('nv-dave-and-busters-540', i, result='same', new=None, what_changed=None)
O[('nv-weho-provisions-co-601', 0)] = {'skip_window': 0, 'why': 'temporarily closed; the happy hour was not withdrawn'}

# Still unreadable after a real browser
up('nv-bavarian-bierhaus-121', 0, result='couldnt_load', verify_reason="Couldn't re-check in Dec 2026: the venue's specials page says it is being updated")
up('ik-13745', 0, result='couldnt_load', verify_reason="Couldn't re-check in Dec 2026: the venue's happy-hour page is a placeholder")
up('nv-p-f-changs-439', 0, result='couldnt_load', verify_reason="Deals match the chain's Dec 2026 menu, but it posts no times for this location")
up('ik-12184', 0, result='couldnt_load', verify_reason=V['ik-12184']['windows'][0].get('verify_reason'))

# Settled, with a caveat
up('ik-14947', 0, **low("Only an undated chalkboard photo on the venue's site shows this, and it gives no days"))
up('ik-18632', 0, **low("The venue's menu gives the lunch hours and price but no days"))
up('ik-14558', 0, **med)
up('ik-14558', 0, what_changed="days and times confirmed on the venue's home page; it no longer posts a price or a bar-only limit")
up('ik-9316', 0, **med)
up('ik-17673', 0, **med)
up('ik-17673', 0, what_changed='Friday added; the venue now posts this happy hour itself, but no items or prices, so the 2020 and 2022 deals are off')
up('nv-jwb-grill-425', 0, **low("The venue posts the times but no deals; the deals are from an older guide listing"))
up('ik-14440', 2, **low("Only Visit Music City's listing shows this; the venue's site doesn't"))
R = 'nv-ramones-oyster-bar-and-citrus-club-625'
nd = [{'type': 'food', 'desc': '$2 Blue Point oysters (in the page highlights only)', 'price': 2}] + V[R]['windows'][0]['deals']
up(R, 0, result='changed', new={'days': ['MON', 'TUE', 'WED', 'THU'], 'start': '17:00', 'end': '18:00', 'area': None, 'kind': 'happy_hour', 'deals': nd},
   what_changed='start 16:00 -> 17:00; the page posts the happy hour again and adds $2 oysters', **low('The page lists Mon–Thu but also says "Closed Mondays"'))
up('nv-silo-920', 1, **low(V['nv-silo-920']['windows'][1].get('verify_reason')))
up('ik-17384', 0, **med)
up('ik-20004', 1, what_changed='the Dec 23 post ends it at 6pm')
up('nv-etch-303', 0, what_changed='featured cocktails rotated (same $9)')
up('ik-12246', 2, what_changed='the weekend list is gone from the menu; 2-for-1 mimosas are what it posts for Sat-Sun')

# Hours: this week's holiday rows are not the regular week
for i in ('ik-12498', 'nv-game-terminal-201'):
    H[i] = {'result': 'same', 'new_hours': None}
W = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
H['ik-9357'] = {'result': 'changed', 'source': 'https://www.philippechow.com/nashville/', 'quote': 'Sun-Thu 4:30-9:00 PM, Fri-Sat 4:30-10:00 PM',
                'new_hours': {d: [['16:30', '22:00' if d in ('FRI', 'SAT') else '21:00']] for d in W}}
hs = json.loads(json.dumps(V['ik-2613']['hours'])); hs['THU'] = [['11:00', '22:00']]; hs['SUN'] = [['09:00', '21:00']]
H['ik-2613'] = {'result': 'changed', 'source': 'https://www.thehamptonsocial.com/nashville', 'new_hours': hs, 'quote': 'Thu 11AM-10PM, Sun 9AM-9PM'}

# Chrome C
O[('ik-8589', 0)] = {'index': 0, 'result': 'same', 'source_opened': 'https://bluesushisakegrill.com/happy-hour-t2', 'new': None, 'what_changed': None}
up('ik-14147', 0, result='same', new=None, what_changed=None)
up('ik-19427', 0, result='changed', new={'days': ['TUE', 'WED', 'THU', 'FRI'], 'start': '17:00', 'end': '19:00', 'area': 'bar', 'kind': 'happy_hour', 'deals': []},
   source_opened='https://experiencezuzu.com/nashville/', what_changed='the venue posts the days and times but no deals, and Nashville Guru no longer lists the four shown before', **low('The venue posts 5–7pm, but its FAQ says 5–6pm'))
up('ik-18919', 0, result='couldnt_load', verify_reason="Couldn't re-check in Dec 2026: the venue's site is a placeholder and its recent posts don't mention it")
up('ik-5323', 0, **med)
up('ik-5323', 0, what_changed='Mon-Fri, not daily, with $5 and $10 lists (the venue\'s Instagram highlight); paused for December')
up('ik-3389', 0, what_changed="half-price tap wine is no longer on the venue's page")
up('ik-11236', 1, gone_evidence='the Backbar 5-7pm happy hour is off the home page, menus and Instagram')
for i in (0, 1):
    O[('ik-12498', i)]['new']['area'] = 'whole restaurant'
for n, (days, deals, note) in enumerate([
    (['FRI', 'SAT'], [{'type': 'drink', 'desc': 'Half-off Golden Hour drinks', 'price': 'half price'}, {'type': 'food', 'desc': 'Specially priced late-night food (prices not posted)', 'price': None}], 'Late Night, with live music.'),
    (['MON'], [{'type': 'drink', 'desc': 'Cocktails', 'price': '$8'}, {'type': 'food', 'desc': 'Specially priced plates, such as Detroit Style Cheesesteak Tacos and the Hunter House Burger (prices not posted)', 'price': None}], 'Industry Night.')]):
    EXTRA.append({'id': 'ik-13100', 'add_window': {'days': days, 'start': '21:00', 'end': '23:30', 'area': None, 'kind': 'happy_hour', 'deals': deals,
        'sources': ['https://thedetroitcowboy.com/events'], 'corroborated': False, 'confidence': 'med', 'notes': note}, 'why': "on the venue's events page, 2026-12-22"})

# plain words for notes that a card can show (inKind `notes`)
for (vid, i), t in {('ik-8589', 1): 'no happy-hour drinks on Sunday at this location (the chain page: Sunday drinks are Naperville only)',
    ('ik-12498', 0): 'deals are $1, $2 and $3 off, not 50% off', ('ik-12498', 1): 'deals are $1, $2 and $3 off, not 50% off',
    ('ik-9316', 0): 'now Tue-Sat, not Wed-Fri; same time and deals', ('ik-9315', 0): 'cocktails $11 -> $12; wine now $10 by the glass', ('ik-9315', 1): 'cocktails $11 -> $12; wine now $10 by the glass',
    ('ik-11236', 0): 'wine $7 -> $10; $3 lager; more items at $3-$8', ('ik-12246', 0): 'half-off wine and drafts replaced by a $3-$9 list',
    ('ik-12246', 1): 'Monday carries the full happy hour list all day', ('ik-13246', 0): 'food is $7-$16 Tue-Fri; the $25 burger and bottle is Monday only',
    ('ik-17564', 0): 'in the lounge; days, times and prices unchanged'}.items():
    up(vid, i, what_changed=t)
