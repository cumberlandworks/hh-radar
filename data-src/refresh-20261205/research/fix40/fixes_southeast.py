# fix40: the executor's fixes for Antioch, Hermitage & Donelson (exec'd by combine_fix40.py).

# Chili's Opry Mills: the location page is undated, so med; renamed to its Google listing name (two Chili's this run).
v = by["Chili's Grill & Bar (Opry Mills)"]
v['name'] = "Chili's Opry Mills"
med_undated(v, 'the location page is undated, so med.')
for w in v['windows']:
    if not w.get('notes'):
        w.pop('notes', None)

# Saltgrass Opry Mills: the location page posts Mon-Fri 3-7pm and no deals; the chain's bar page says times and prices
# vary by location, so its prices stay off (brief step 11). Undated page: med. The empty-deals pass re-checks it.
med_undated(by['Saltgrass Steak House (Opry Mills)'], 'the location page is undated, so med.')

# The Cheesecake Factory Opry Mills: undated location page, so med (fix33's Franklin record is med too). Its happy-hour
# menu page is a script-built page; the Chrome page read fills the deals (apply_chrome_pages.py).
v = by['The Cheesecake Factory (Opry Mills)']
v['name'] = 'The Cheesecake Factory Opry Mills'
med_undated(v, 'the location page is undated, so med.')

# Dave & Buster's Opry Mills: the Nashville location page says "Available Mon-Fri from 4-7PM & Sun-Thu from 10PM-close",
# and its fine print (read with curl) gives two different offer lists "in select Dave & Buster's locations. Times and
# offers vary by location." The researcher kept only the $5 22 oz domestic draft, the one item in both lists.
for w in by["Dave & Buster's (Opry Mills)"]['windows']:
    w['notes'] = (("Late-night happy hour. " if w['start'] == '22:00' else '') +
                  "The location page's fine print says times and offers vary by location.")
by["Dave & Buster's (Opry Mills)"]['name'] = "Dave & Buster's"
