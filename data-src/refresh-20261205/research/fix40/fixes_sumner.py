# fix40: the executor's fixes for Hendersonville & Gallatin (exec'd by combine_fix40.py).

# Jonathan's Grille Gallatin: rebuilt from the chain's one specials page (fixes_common.jonathans). The researcher had
# high from an undated chain page (now med) and Sunday's wine as a happy hour (now a special, as fix33's Franklin).
rec = jonathans("Jonathan's Grille Gallatin", '224 Maharris Drive', 'Gallatin', '37066',
                'Gallatin at 224 Maharris Drive (no ZIP; 37066 from the MapQuest listing, as the researcher found)')
lead = "Jonathan's Grille"
out['added'].remove(by.pop(lead)); rec['lead'] = lead; out['added'].append(rec); by[lead] = rec

# Jonathan's Grille Hendersonville: not a lead. The chain's locations page lists "HENDERSONVILLE 307 Indian Lake
# Boulevard, Hendersonville, TN", and the one specials page covers it (the runbook's Toot's rule). ZIP from Nominatim
# (37075, the Indian Lake Blvd ZIP the other Streets of Indian Lake leads post).
rec = jonathans("Jonathan's Grille Hendersonville", '307 Indian Lake Boulevard', 'Hendersonville', '37075',
                'Hendersonville at 307 Indian Lake Boulevard (no ZIP; 37075 is the Indian Lake Blvd ZIP)')
rec['lead'] = "Jonathan's Grille Hendersonville (executor, from jonathansgrille.com)"
out['added'].append(rec); by[rec['lead']] = rec

# M.L. Rose Gallatin: not a lead. The chain's specials page lists Gallatin among its locations; its own page
# (mlrose.com/gallatin/) posts the same Neighbor Hour and Thursday all day.
rec = mlrose('M.L. Rose Gallatin', '2145 Nashville Pike, Ste. 100', 'Gallatin', '37066', 'https://mlrose.com/gallatin/',
             {'MON': [['11:00', '22:00']], 'TUE': [['11:00', '22:00']], 'WED': [['11:00', '22:00']], 'THU': [['11:00', '23:00']],
              'FRI': [['11:00', '23:00']], 'SAT': [['10:00', '23:00']], 'SUN': [['10:00', '21:00']]})
rec['lead'] = 'M.L. Rose Gallatin (executor, from mlrose.com)'
out['added'].append(rec); by[rec['lead']] = rec

# Chili's Hendersonville: the location page is undated, so med; the Google listing name keeps it apart from Chili's
# Opry Mills in the Day Grid (fix39's Champy's lesson).
v = by["Chili's Hendersonville"]
v['name'] = "Chili's Hendersonville"
med_undated(v, 'the location page is undated, so med.')
for w in v['windows']:
    w.pop('notes', None)

# Rock'n Dough Gallatin: the linked whiskey list PDF ("Gallatin-Whiskey-List-6.14.25.pdf") read on the Mac
# (pdf2txt.swift), page 11: "Whiskey Wednesday 1/2 off select whiskies, All Day! Prices listed are for 2oz pours".
# It agrees with the location page. The location page is undated, so med.
v = by["Rock'n Dough Pizza & Brewery"]
w = v['windows'][1]
w['research_notes'] = ("Listed on the Gallatin location page. fix40 executor: read the linked whiskey list PDF "
                       "(Gallatin-Whiskey-List-6.14.25.pdf) on the Mac, page 11: 'Whiskey Wednesday 1/2 off select whiskies, "
                       "All Day! Prices listed are for 2oz pours'.")
w['notes'] = 'Whiskey Wednesday, all day: from the 11:00 opening.'
w['deals'][0]['desc'] = 'Half off select whiskeys (2 oz pours)'
med_undated(v, 'the location page is undated, so med.')
for w in v['windows']:
    if not w.get('notes'):
        w.pop('notes', None)

# Brixx Hendersonville: the menu PDF the researcher handed off (NSP-A-2026-01_HNDVLE.pdf) read on the Mac: food and
# soft drinks only, no happy hour. Stays not added.
na['Brixx Wood Fired Pizza + Craft Bar']['detail'] = (
    'fix40 executor: the location page shows no happy hour; its Hendersonville menu PDF (NSP-A-2026-01_HNDVLE.pdf, read on '
    'the Mac) is food and soft drinks only.')
# The Local Hendersonville: the menu page's two images (2025/09) read on the Mac: food only, no happy hour or specials.
na['The Local Hendersonville']['detail'] = (
    "fix40 executor: the menu page's two images (uploaded 2025/09) read on the Mac are the food menu, with no happy hour or "
    "specials; the site says only 'daily specials'.")
