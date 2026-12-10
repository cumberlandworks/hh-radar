# fix40: the executor's fixes for Mt. Juliet & Lebanon (exec'd by combine_fix40.py).
# The researcher's `research_notes_batch` key (not in the brief's shape) is dropped; its points are below or in the
# not-added details.
out.pop('research_notes_batch', None)

# Jonathan's Grille Mt. Juliet: rebuilt from the chain's one specials page (fixes_common.jonathans), so all three
# locations in this run carry the same windows. The researcher's record had the same times; Ladies Night is now a special.
undrop_rec = jonathans("Jonathan's Grille Mt. Juliet", '613 S Mt. Juliet Rd', 'Mt. Juliet', '37122',
                       "Mt. Juliet at 613 S Mt. Juliet Rd (no ZIP; 37122 is the town's)")
lead = "Jonathan's Grille (Mt. Juliet)"
out['added'].remove(by.pop(lead)); undrop_rec['lead'] = lead; out['added'].append(undrop_rec); by[lead] = undrop_rec

# M.L. Rose Mt. Juliet (Providence): the researcher saw only the location's Toast page (403). Its own page and the
# chain's specials page (one for every location) post Neighbor Hour; see fixes_common.mlrose.
undrop('M.L. Rose Craft Beer & Burgers', mlrose('M.L. Rose Mt. Juliet', '401 S Mt. Juliet Road, Ste 130', 'Mt. Juliet', '37122',
       'https://mlrose.com/mt-juliet/',
       {'MON': [['11:00', '21:00']], 'TUE': [['11:00', '21:00']], 'WED': [['11:00', '21:00']], 'THU': [['11:00', '22:00']],
        'FRI': [['11:00', '22:00']], 'SAT': [['10:00', '22:00']], 'SUN': [['10:00', '21:00']]}))

# Town Square Social: the researcher didn't open the Menu page. Read with curl: a page list with no menu text and no
# happy hour; Specials and Drinks show none either.
na['Town Square Social']['detail'] = ("fix40 executor: sociallebanon.com's Menu, Specials and Drinks pages (curl) show no happy "
                                      'hour.')
# Red Robin Mt. Juliet: the location page is Forbidden (403) to the fetch tool; the chain's happy-hour page names
# neither Tennessee nor all locations (brief step 11). Same as fix39's Red Robin (Murfreesboro); search extracts not used.
na['Red Robin Gourmet Burgers (Mt. Juliet)']['detail'] = (
    "fix40: the location page is Forbidden (403); the chain page names neither Tennessee nor all locations; search extracts not "
    "used (the runbook's Red Robin rule).")
na['Calabria Italian Kitchen']['detail'] = ('Calabria Brickoven Pizzeria, 1209 N Mt. Juliet Rd: no own site; OpenTable lists '
                                            '"happy hour" as a feature with no times.')
