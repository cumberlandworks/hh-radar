# fix40: exec'd by finish_fix40.py for southeast. The closure check's outcome and the hand-set points.
# PTS: the geocoder gave all five Opry Mills venues the same street-level point (Opry Mills Drive). Nominatim POI hits
# (searched by name on Opry Mills Drive, 2026-12-10) for three; The Cheesecake Factory is inside the mall, so it takes the
# mall's own Nominatim point ("Opry Mills, Nashville", retail). Bavarian Bierhaus has no POI hit and keeps the street hit.
PTS = {
    "Dave & Buster's": (36.2060234, -86.6942438, "Dave & Buster's, Opry Mills Drive, Nashville", 'POI hit (Nominatim, restaurant)'),
    'Saltgrass Steak House': (36.2053536, -86.6934757, 'Saltgrass Steak House, Opry Mills Drive, Nashville', 'POI hit (Nominatim, restaurant)'),
    "Chili's Opry Mills": (36.2026912, -86.6931845, "Chili's, Opry Mills Drive, Nashville", 'POI hit (Nominatim, restaurant)'),
    'The Cheesecake Factory Opry Mills': (36.2036044, -86.6923697, 'Opry Mills, Nashville', 'the mall it is inside (Nominatim, retail)'),
}
# Closure check: would-be adds are open (Bavarian Bierhaus: Nashville Guru confirmed 2026-06-12; Dave & Buster's: grand
# reopening 2026-05-22) or unclear on the web, and every one shows an open Google listing with no banner (Cheba Hut:
# see hours-google.json). Unclear + Google open passes. None removed.
NOT_CLOSED = {
    "O'Charley's Restaurant & Bar (Hermitage)": ('closed / moved',
        'https://www.wsmv.com/2026/09/09/ocharleys-locations-across-middle-tennessee-are-closing-heres-what-we-know/',
        "WSMV (2026-09-09) lists Hermitage among the O'Charley's closed that day; Google 'Permanently closed' (5500 Old Hickory "
        'Blvd; Chrome, 2026-12-10).'),
}
