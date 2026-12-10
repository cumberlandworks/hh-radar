# fix40: exec'd by finish_fix40.py for sumner. The closure check's outcome (closure-web.json + the Chrome banners in
# hours-google.json), under the closure rule (TJ, 2026-11-04). Would-be adds: all 5 (and the 2 executor adds) are
# "unclear" on the web and show an open Google listing with no banner: unclear + Google open passes. None removed.
NOT_CLOSED = {
    'Birdie Bros Bar & Restaurant': ('closed / moved', 'https://www.restaurantji.com/tn/hendersonville/birdie-bros-bar-and-restaurant-',
        "Google listing 'Permanently closed' (300 Indian Lake Blvd Ste E160; Chrome, 2026-12-10); its site's hosting is suspended. "
        'The web check found no dated closure story (reviews from March 2026 describe it open), so the banner is the source.'),
}
