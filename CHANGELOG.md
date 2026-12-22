# Changelog

## 2026-12-22 — BLOCK-hh-radar-fix41: holiday drift check and holiday note

v2.13. TJ, 2026-12-22 16:18: "lets do another inkind and happy hour check." His picks: "Drift check (Recommended)" and
"Holiday note (Recommended)".

- **C1, inKind roster** (12,510 locations, 230 in Tennessee, 188 in the metro): 1 gone, 9 new, nothing else that matters
  changed. **Removed: 51 North Taproom** (closed for good December 13, 2026, NewsChannel 5 and Google). **Added, no happy
  hour found: 7** (Black Elm Coffee x3, The Cupcake Collection x2, Ingrassia & Sons, E+ROSE Wedgewood-Houston #2). CHERRIES
  joined inKind and was already listed, so its record became the inKind one. 615chuTNey is on the roster but Google says
  "Permanently closed": not added.
- **C2, closure check on all 180 non-inKind venues:** 158 open on dated 2026 evidence, 20 unclear on the web but open on
  Google, Henrietta Red still closing in April 2027, WeHo Provisions still temporarily closed. **No removals.**
- **C3, drift check:** 8 of the 60 sampled windows had changed or gone (13%, over the block's limit of 7), so **every
  window was re-opened**: 330 same, 39 changed, 4 gone, 5 couldn't load, 55 skipped (54 whose only source is a third
  party that still says the same, so their dates stay; and WeHo). Hours: 182 same, 6 changed, 18 couldn't load, 50 skipped.
  - Gone: JBJ's Bottoms Up Brunch, Playdate's Thursday $8 day, Ramone's Saturday happy hour, Verna's 5–7pm Backbar one.
  - Added: The Detroit Cowboy's Late Night (Fri–Sat) and Industry Night (Mon), 9–11:30pm; and **Pooky Jane's Kitchen &
    Pub** (Hermitage's first), whose own specials page now posts Wed–Fri 3–7pm and a Tuesday two-for-one.
- **C4, watchlist:** every item re-checked and the list rewritten. Settled among others: Philippe Chow's opening time, The
  Side Piece, Chauhan, Mojo's, Cheba Hut, Kayne Prime, Moto, and Turkey and The Wolf's own site.
- **C5, posted holiday changes:** 83 venues have posted something. 76 dated closures (`temp_closed`) at 70 venues, and 26
  windows at 21 venues are paused on a date the venue is open but shuts early (new `paused` field on the window, a
  validator rule and tests). The card says "Closed Dec 25" or "No happy hour Dec 24". A window is paused when the posted
  hours leave half or less of it.
- **C6, holiday note:** "Holiday weeks: many happy hours pause Dec 24–25 and Dec 31–Jan 1. Check before you go." at the top
  of NOW and the Day Grid, December 23 through January 2 on the page's clock, then gone.
- **C7, spot check:** round 1, 18 of 20 (90%), so one round. The other two were Chauhan (the checker found only Apple Maps,
  which says every day; the venue's home page, read in a browser, says Sunday–Thursday) and Kayne Prime (its site refuses
  the fetch tools; read in a browser). No fixes.
- **C8, chores:** `.gitignore` for `__pycache__/`; sitemap lastmod and `generated` are 2026-12-22; `og-preview.png` and the four
  LinkedIn shots re-taken (Live now is still 212, but West, Gulch and Hermitage moved, and the old ones led with 51 North).
- **Tests (279):** 5 new (the note's first day, last day and day after; pauses; the card line; the validator), and 13 counts
  pinned to the data moved.
- **Data:** 360 → 367 venues (inKind 180 → 187, non-inKind 180), 440 → 433 windows.

## 2026-12-10 — v2.12.1: two Jonathan's Grille locations in Murfreesboro & Smyrna (fix40 addendum)

TJ, on the fix40 report ("Should I add the Smyrna and Murfreesboro Jonathan's to that zone as a small addendum?"):
"Yes, add them".

- **Added: Jonathan's Grille Smyrna** (160 W Sam Ridley Pkwy, 37167) **and Jonathan's Grille Murfreesboro** (2911
  Medical Center Pkwy, 37129), 12 windows (8 happy hour, 4 special; all med). The chain's locations page lists both, and
  its one daily-specials page covers every Tennessee location; fix39's discovery had set Jonathan's aside as another
  town. Same builder as fix40's three Jonathan's, so all five carry the same windows. ZIPs from each Google listing.
- **Checks:** closure check (Smyrna open: the Times Free Press, 2026-10-23, calls it recently opened; Murfreesboro unclear
  on the web, open on Google with no banner: pass). Nominatim: a house hit for Murfreesboro, a street-level hit for
  Smyrna, both in their own towns. No empty deals, no unopened menus, midnight as 00:00.
- **Spot check: 10 of 10 hits** (10 random of the 12 new windows, seed 401; both locations on the locations page, days,
  times and prices as the specials page posts them).
- **Merge:** `merge_v2zone.py --addendum --suffix b` on `venues-20261210-11-southeast.json` →
  `venues-20261210-12-rutherford-b.json` (= venues.json) and `not-added-rutherford-b.md`. `coverage.v2_zones_done` is
  unchanged; the coverage text's count is 180.
- **Tests (274):** the per-zone count (rutherford 25 → 27) and the version pin. `logic.js` did not change.
- **Images:** the og framing's Live now went 210 → 212 (both new locations run Tuesday's all-day happy hour), so
  `og-preview.png` and the four LinkedIn shots were re-taken, as in fix40.
- **Data:** 358 → 360 venues, 428 → 440 windows. `generated` stays 2026-12-10, and so does the sitemap lastmod.

## 2026-12-10 — BLOCK-hh-radar-fix40: wilson, sumner and southeast happy hours

v2.12. The last three town zones in one run, under the v2zone block and its runbook, with the fix40 notes: Mt. Juliet &
Lebanon (09), Hendersonville & Gallatin (10), Antioch, Hermitage & Donelson (11). **All 11 research zones are done**, so
the coverage "so far" note is gone in All.

- **Leads: 87.** fix38's 4 + 18 + 8, plus a discovery pass first (one Sonnet agent per zone: happy hour, reverse and
  late-night happy hour in each town, and Providence Marketplace / downtown Lebanon, the Streets of Indian Lake /
  downtown Gallatin, Opry Mills / Gaylord Opryland): **16, 16 and 25 new leads** after the executor's dedupe (one wilson
  lead was in Lebanon, Pennsylvania). Two more venues came from chains' own location lists: Jonathan's Grille
  Hendersonville and M.L. Rose Gallatin.
- **Added: 14 non-inKind venues, 36 windows** (24 happy hour, 12 special; 35 med, 1 high):
  - Mt. Juliet & Lebanon (3): Barrel House (week post, Dec 10–16), Jonathan's Grille Mt. Juliet, M.L. Rose Mt. Juliet.
  - Hendersonville & Gallatin (5): Chili's Hendersonville, Jonathan's Grille Gallatin and Hendersonville, M.L. Rose
    Gallatin, Rock'n Dough Pizza & Brewery.
  - Antioch, Hermitage & Donelson (6), all Donelson & Opry Mills: Bavarian Bierhaus, Chili's Opry Mills, The Cheesecake
    Factory Opry Mills, Saltgrass Steak House, Dave & Buster's, Cheba Hut Donelson.
  - Lebanon, Antioch and Hermitage still have none.
- **Not added: 75.** No happy hour found 70 (most discovery leads were bar listings; Brixx's menu PDF and The Local's menu
  images, read on the Mac, are food only; Red Robin Mt. Juliet's location page is Forbidden); closed / moved 2 (Birdie Bros,
  Google "Permanently closed"; O'Charley's Hermitage, WSMV 2026-09-09 and Google); outside the zone 2 (Tavern 76 is in
  White House, White Squirrel in Bowling Green); guide not confirmed in 2026 1 (Pooky Janes: a 2025 press release only).
- **Executor reads:** Jonathan's Grille's one specials page and locations list (the three locations share builders, and
  follow fix33's Franklin record); M.L. Rose's specials and location pages (the Mt. Juliet researcher saw only Toast);
  Rock'n Dough's whiskey list PDF (Whiskey Wednesday, all day); Dave & Buster's fine print (offers vary by location: only
  the $5 draft in both lists). Chrome: The Cheesecake Factory Opry Mills' script-built happy-hour menu (deals filled),
  Cheba Hut (no Opry Mills hut; the Donelson one posts Mon–Fri 3–6, no prices), Sam's (now Sam's Place) and The Chop
  House (no happy hour).
- **Closure check:** 2 open on dated 2026 activity, the rest unclear on the web; every add shows an open Google listing
  with no banner (pass). The researchers' "closed" calls: Birdie Bros and O'Charley's confirmed; Nashville Palace is open
  (its domain is a for-sale page), and has no happy hour found.
- **Geocode:** every point in its own town; five Opry Mills stores shared one street-level point, so four took Nominatim
  POI hits (The Cheesecake Factory the mall's own point). Every add's hood is the town its address names.
- **Empty-deals pass:** Saltgrass and Cheba Hut, no deals posted anywhere; no `-corr` file. Midnight is 00:00 throughout;
  no unopened-menu or image-menu warnings.
- **Spot check: round 1, 9 of 10 hits**, 0 misses, 1 unverifiable (Cheba Hut's site answers the fetch tools with 429; the
  Chrome agent read it). The Cheesecake Factory was a hit on times; its prices rest on the Chrome read.
- **Tests (274):** the per-zone counts (wilson 6 → 9, sumner 4 → 9, southeast 8 → 14), the "so far" note (now gone:
  all 11 done), and a new label-row pin (the three zones' rows in All: Mt. Juliet; Hendersonville and Gallatin; Donelson
  & Opry Mills).
- **Data:** 344 → 358 venues (180 inKind), 392 → 428 windows. `generated` stays 2026-12-10 (fix39's date), and so does
  the sitemap lastmod.

## 2026-12-10 — BLOCK-hh-radar-fix39: rutherford happy hours

v2.11. The first town-zone run: Murfreesboro & Smyrna (Murfreesboro, Smyrna, La Vergne), under the v2zone block and
its runbook, with fix38's notes.

- **Leads: 34.** fix38's 32 (Murfreesboro 26, Smyrna 5, La Vergne 1), plus 2 from a light discovery pass (open searches
  for happy hour, reverse happy hour and late-night happy hour in each town): Drake's Murfreesboro and Chappy's (Smyrna).
  One more venue came from a venue's own site: Toot's Smyrna (toots.com lists it beside the three Murfreesboro Toot's).
- **Added: 15 non-inKind venues, 24 windows** (17 happy hour, 7 special): Boro Bourbon & Brews; Cedar Glade Brews;
  Champy's Murfreesboro and Champy's Smyrna; Cinco De Mayo (Smyrna); Drake's Murfreesboro; Firebirds; M.L. Rose (Murfreesboro);
  Memories Bar & Grill (La Vergne); Parthenon Grille; Puckett's (Murfreesboro); Toot's West, Broad Street, South and
  Smyrna. By town: Murfreesboro 11, Smyrna 3, La Vergne 1. Confidence: 2 high, 13 med, 9 low.
- **Not added: 20.** No happy hour found 14 (Bar Louie and BJ's post no times; Red Robin's location page is Forbidden to
  every tool, and its times were only in search extracts); guide not confirmed in 2026 4 (Hank's Honky Tonk's only
  source is a June 2026 Murfreesboro Pulse round-up with no confirmed mark); closed / moved 2 (Hickory Falls, by its own
  site, closed December 26, 2025; Party Fowl Murfreesboro, a dated Pulse story and Google "Permanently closed").
- **Executor reads:** Puckett's Murfreesboro bar menu PDF (July 2026: Blue Raider Happy Hour, now high); Drake's
  happy-hour page (names Murfreesboro); Toot's one drink menu (2025, rendered: "Happy Hour 8PM to close every night",
  low, applied to all four locations); Cinco De Mayo's flyer image (May 2024, low; its Smyrna "Daily Happy Hour" link
  opens version #1); Champy's two menu PDFs (food only). Chrome: Google banners for 18 venues, three blocked pages.
- **Closure check:** 9 open on dated 2026 activity, 8 unclear but open on Google with no banner (pass). None removed
  among the adds.
- **Empty-deals pass:** 3 windows (both Champy's, Memories), no deals posted anywhere; no `-corr` file.
- **Spot check: round 1, 9 of 10 hits**, 0 misses, 1 unverifiable (Cinco De Mayo's image; the executor read it). On
  the checker's note, both Champy's windows went from high to med (undated pages).
- **Tooling:** `merge_v2zone.py` knows the four town zones (ORDER 8–11, their labels), takes `--out` (the town zones'
  files live in `refresh-20261205/`), and keeps the coverage text's tail (fix37's segment was being dropped).
  `apply_corrections.py` records a removal in the not-added file beside its out file.
- **Tests (273):** the per-zone counts (rutherford 10 → 25), the "so far" note (Murfreesboro & Smyrna joins), a new
  label-row pin (the rutherford row names Murfreesboro, Smyrna and La Vergne in All), and the map-exempt check compared
  sorted (the merge re-sorts the file by name, which moved fix37's appended rows; their content is unchanged).
- **Data:** 329 → 344 venues (180 inKind), 368 → 392 windows. `generated` 2026-12-10; sitemap lastmod too.

## 2026-12-09 — v2.10.1: no sideways scroll from 600px up

TJ, on fix38's report ("Should I fix the sideways scroll now?"): "Yes, fix it".

- **The bug:** the toolbar wrapped only under 600px, so the inKind note's full-width box (`flex: 1 0 100%`, from v2.7)
  could not leave the pill row and ran past the right edge. From 600px up the page scrolled sideways: 1939px wide at
  1280, 1442 at 768, 1731 on an 844x390 landscape phone. Portrait phones were fine. It was there since v2.7.
- **The fix (CSS only):** the toolbar wraps at every width. The note sits after the pills when it fits (about 1030px
  and up: the same place as before) and drops to its own line under them when it does not (600 to about 1030px, and
  landscape phones). Portrait phones keep it on its own line as before. On landscape phones the toolbar may now shrink
  to the screen.
- **Checked** in headless Chrome at 1440, 1280, 1024, 900, 768, 600, 599, 375, 844x390 and 667x375, on Now, Now with
  the map and the Day Grid: the page is never wider than the screen. At 1280 and 1440 and on portrait phones every
  toolbar item is where it was. A test checks the four CSS rules. No data change; `generated` stays 2026-12-08. og-preview.png (1440 wide)
  doesn't change.

## 2026-12-09 — BLOCK-hh-radar-fix38: v2.10, town zones around Nashville, and their leads

**TJ, verbatim (2026-12-05):** "...and pull in sourounteding towns including Murfuressburo etc." His picks: "The ring
around Nashville (Recommended)" and "Split into town zones (Recommended)".

- **C1, four town zones** replace most of `outer` (12 zones, 39 hoods):

  | key | label | hoods | hue |
  |---|---|---|---|
  | `rutherford` | Murfreesboro & Smyrna | Murfreesboro, Smyrna, La Vergne (new) | 11 |
  | `wilson` | Mt. Juliet & Lebanon | Mt. Juliet, Lebanon (new) | 170 |
  | `sumner` | Hendersonville & Gallatin | Hendersonville, Gallatin | 315 |
  | `southeast` | Antioch, Hermitage & Donelson | Antioch, Hermitage, Donelson & Opry Mills | 220 |
  | `outer` | Outer suburbs | Dickson, Lewisburg | 35 |

  - **Antioch/Hermitage is split** by street address. Antioch: Slim & Husky's (Hickory Hollow Pkwy) and Prince's Hot
    Chicken (Tanger Outlets, Cane Ridge Pkwy). Hermitage: Salvo's and Flour Your Dreams (Dodson Chapel Rd), Steam Boys
    (37076) and Surefire Coffee (Old Hickory, 37138; filed under Hermitage, its nearest town center). Sindoore (457
    Donelson Pike, 37214) moves to Donelson & Opry Mills.
  - **New centroids** at the town centers of La Vergne, Lebanon, Antioch and Hermitage.
  - **The hues** pass the chips' contrast bar in both themes (the existing hues' minimums: 4.72:1 ink on the light
    fill, 4.33:1 fill on the page, 4.85:1 ink on the dark fill). Each is at least as far from every other hue as the
    closest existing pair (CIELAB). A test measures both.
  - **Every venue re-zoned by address** with `data-src/hood_zone.js` `rezoneHood`: the town its address names, then the
    Antioch, Hermitage and Donelson ZIPs, then a valid hand-set hood. Only hood, zone and the neighborhood labels moved
    (28 venues); no data changed, and `generated` stays 2026-12-08. Step: `data-src/refresh-20261205/
    venues-20261209-05-town-zones.json`.
  - **Venues per zone, before → after:** downtown 53, gulch 71, north 34, east 30, south 33, west 21, franklin 57
    (all unchanged); outer 30 → 2; rutherford 10, wilson 6, sumner 4, southeast 8.
  - **They show like Franklin & Brentwood.** The Where sheet and the desktop chips list all four. Under the map, a label
    row appears once one of a zone's hoods has a happy hour (v1.16): today that is Murfreesboro & Smyrna (Murfreesboro).
  - **The coverage "so far" note is back.** `V2_ZONE_KEYS` holds the 11 research zones, and the note lists the 7 that are
    done. The Live now = sheet = chip sum test passes in both scopes.
- **C2, leads** for the four zones (`data-src/refresh-20261205/leads/leads-<key>.json`, built by `build_town_leads.js`;
  method and failures in `leads/fetch-log-towns.md`):
  - **rutherford 32** (Murfreesboro 26, Smyrna 5, La Vergne 1). **wilson 4** (Mt. Juliet 4, Lebanon 0; under 10).
    **sumner 18** (Hendersonville 16, Gallatin 2). **southeast 8** (Donelson & Opry Mills 7, Hermitage 1, Antioch 0;
    under 10).
  - **By source:** Happy Hopper 19, Nashville Guru 1, OpenTable 3 (the ones fix33 set aside), local outlets 2, and
    others 41 (mostly Atly and search summaries: weak until a zone run confirms them).
  - None is already listed. OpenTable's city pages all 404, Happy Hopper has no La Vergne or Mt. Juliet directory, and
    no local outlet or visitor bureau publishes a happy-hour guide for these towns.
- **C3:** `APP_VERSION`, `logic.js?v=`, `venues.json?v=` (with its preload) and `version.txt` are v2.10. README: the zone
  list and coverage note. Tests: 271 (4 new: the town zones, their hues, the address re-zone, the 11-zone note).
  - **og/LinkedIn re-taken:** the desktop zone chips now wrap onto a second row, and the row under the map names
    Murfreesboro & Smyrna (Live now unchanged, 188). Before copies are in the thread's `shots-fix38-20261205/promo/`.
  - `sitemap.xml` is unchanged (`generated` didn't move).

## 2026-12-08 — BLOCK-hh-radar-fix37: v2.9, the December re-check of all 313 venues

**TJ, verbatim (2026-12-05):** "I want to double check and update the Happy Hour and Inkind in Nashville.  - and pull in
sourounteding towns including Murfuressburo etc." His pick for this block: "Re-open every source". The towns are fix38.

**Before → after:** 313 venues (159 inKind, 154 non-inKind), 378 windows → **329 venues (180 inKind, 149 non-inKind),
368 windows**. Data chain in `data-src/refresh-20261205/`: `venues-20261208-01-roster-corr` → `-02-recheck-corr` →
`-03-closure-corr` → `-04-inkind-new` (installed as `venues.json`, `generated` 2026-12-08).

| Zone | Venues | Windows | Added | Removed | Windows changed / gone |
|---|---|---|---|---|---|
| Downtown | 52 → 53 | 51 → 51 | 1 | 0 | 8 / 0 |
| Gulch & Midtown | 73 → 71 | 102 → 94 | 2 | 4 | 14 / 6 |
| East | 28 → 30 | 43 → 43 | 3 | 1 | 4 / 0 |
| Germantown & North | 31 → 34 | 39 → 40 | 3 | 0 | 4 / 0 |
| South | 31 → 33 | 34 → 36 | 2 | 0 | 5 / 0 |
| West | 20 → 21 | 39 → 39 | 1 | 0 | 2 / 0 |
| Franklin & Brentwood | 53 → 57 | 68 → 63 | 5 | 1 | 6 / 3 |
| Outer suburbs | 25 → 30 | 2 → 2 | 5 | 0 | 0 / 0 |

- **C1, inKind roster** (pulled 2026-12-08; 223 Tennessee rows, 181 in the metro; the raw pull stays in the thread):
  - **Gone:** Connie's Upscale Dive (`ik-11237`) left inKind's roster, so it left the radar (2026-12-08).
  - **New:** 22 venues. 20 have no happy hour (Steam Boys ×5, Surefire Coffee ×8, The Glade Diner, Glade Scoops & Sweets,
    Ziggy's, The Coffee House Cool Springs, Noodles & Company Cool Springs, Grain and Berry, Charmers); the five outer-town
    ones are in `outer` until fix38. AVO and Up-Down were already listed as non-inKind venues: the inKind record took over
    their re-checked windows, hours and point.
  - **Not re-added:** 615chuTNey is still on inKind's roster as Open, but Google says "Permanently closed".
  - **No status changes;** no address or link changes either. (For 97 venues the roster now gives a zip the radar has
    empty; left as is. Ocean Prime's roster point moved 3 miles north of its address; ours kept.) The five app-only links still land on inKind's download page.
- **C2, every source re-opened** (six zone agents, then a browser for what they couldn't read): of 378 windows, **312
  same, 45 changed, 9 gone, 12 couldn't load** (first pass before the browser: 303 / 41 / 6 / 28). Changed and gone
  windows carry "Dec 2026 re-check: …" in their notes. 20 guide-only windows now cite the venue's own page (44 guide-only
  left). Hours: 33 venues' own-site hours changed, 178 the same, 18 couldn't load. Two inKind venues gained a happy hour
  (Middleman, Momotaro). Gone: Sunda New Asian closed (last service Nov 14) and COA's Golden Hour is no longer on its
  site, so both left; Two Hands' all-day specials, Virago's daily happy hour and Live Oak's Friday window (now one Wed–Fri
  window) went.
- **C3, closure check** on all 154 non-inKind venues (`BRIEF-closure-check.md`): 45 open, 108 unclear, 1 closing (Henrietta
  Red, April 2027). Google's banner on the 108: 96 open, 10 no panel, 1 another business (Antler Bar: Cafe Antler), 1
  "Permanently closed" (55 South, Brentwood: removed). Playdate ("closed for the season") and WeHo Provisions (closed
  Dec 7) get open-ended `temp_closed`.
- **C4, watchlist:** the weekly posts moved to Dec 8–14 (Pearl Diver joins them); Lyra's 2025 PDF is still the only menu
  (it lists the drinks too); the Prime + Proper, answer. and Miel mismatches are settled by the venue's or Google's opening
  times (Brugada stays as TJ ruled; Tailor stays open); Kokomo and Granite City are still temporarily closed (Granite City
  reopens Jan 31, 2027 per Yelp); Silo is on its own site (both windows daily, $8 deals) and COA left. `refresh-watchlist.md`
  rewritten.
- **C5, spot check:** unchanged 20/20; changed 17/20, then 17/20 on 20 new windows, then 10/12 on the last 6 untested plus
  the 6 fixed. The misses were fixed (Mr. J's timing, Lola's wine, Lyra's drinks, Present Tense's days, Silo's late window).
  Round 3 is below the runbook's 90%, so by its rule the executor stopped before committing. **TJ, verbatim
  (2026-12-09): "Ship v2.9".**
- **C6:** `sitemap.xml` lastmod 2026-12-08. The og framing's Live now went 192 → 188, so `og-preview.png` and the four
  LinkedIn shots were re-taken (fix33's script, from the local v2.9 preview; before copies in the thread's
  `shots-fix37-20261205/promo/`). One IndexNow ping after the push.
- **C7, feedback path:** one test note sent from the live page at 17:10; the Sheet got it (row 5, 23:10:33 UTC). Send
  works; the empty inbox means nobody has written.
- **C8:** `APP_VERSION`, `logic.js?v=`, `version.txt` and `venues.json?v=` (with its preload) are v2.9. Tests: 267, data
  counts updated with reasons (coverage, priced deals, outside-hours lint, East Saturday, zone chips, map extent, posted
  weeks, Present Tense); `MAP_SEAM_EXCEPTIONS` gains four new venues and moves AVO to its inKind id.

## 2026-11-05 — BLOCK-hh-radar-fix36: v2.8, getting found on Google and Bing

**TJ, verbatim:** "also how do i get this found on seaarches" and "create a code block to help with the Google/bing searches".

- **C1, page basics:** canonical link; new title and a 154-character description, with `og:title` and `og:description` in step;
  `WebApplication` JSON-LD (`areaServed` sits on the Offer, because schema.org doesn't allow it on WebApplication); a static About section above the footer, in the markup so crawlers read it without running the
  app. The on-page subtitle is unchanged. The `<h1>` was already a real one, so it's unchanged too. The description's "300+"
  is a floor, and a test fails if the data drops below it.
- **C2, sitemap:** `sitemap.xml` with `<lastmod>` = `generated`, a test that holds them together, and a runbook step.
- **C3, root site:** new public repo `cumberlandworks/cumberlandworks.github.io` with `robots.txt` and a redirect to
  `/hh-radar/`, so the bare domain stops returning 404.
- **C4, Google Search Console:** URL-prefix property, HTML-tag verification in `index.html`. The page now has literal
  `<html>`, `<head>` and `<body>` tags: Search Console said the tag wasn't in the head while the head was only implied.
- **C5, Bing Webmaster Tools:** not done yet. Bing was signed out, so the import is left for TJ (clicks in the thread's fix36 report).
- **C6, IndexNow:** key file at the repo root; one ping per data release (the curl is in README "Search").
- **C7, housekeeping:** `v2zone_helper.js` and `build_leads.js` find the repo from their own folder, so `node --test` passes
  with the repo anywhere. The thread now has `venues-v2-07-franklin-corr2/3/4.json`.
- **C8:** `APP_VERSION`, `logic.js?v=` and `version.txt` are v2.8. `venues.json?v=` stays 2.7.2: no data changed.

## 2026-11-04 — v2.7.2: Brugada's other days follow Google

TJ, on v2.7.1's open question ("Should Brugada's Tue–Thu and Monday follow Google too?"): "Yes, change them".

- **Brugada:** Tue-Thu 4-6pm with Tripadvisor prices is now Mon-Thu 4-6pm from Google's listing, med, no deals, matching
  v2.7.1's Fri-Sat and Sun windows. No Tripadvisor source is left. The Mon-Thu card keeps its Verify badge and hours sentence:
  the hours on file open at 4:30pm Mon-Thu, after the 4pm start, while Google's panel opens at 4pm. Those hours aren't changed.
  `venues-v2-07-franklin-corr4.json`, from `research/franklin/corrections-franklin-corr4.json`.

## 2026-11-04 — v2.7.1: TJ's calls on the fix35 report

**TJ's calls, verbatim:** "Brugada, use Google's current times (Fri-Sat 3-5pm, Sun 4-6pm) instead of the undated Tripadvisor
ones, confidence med, deals not posted, the source noted. LinQ: keep your 5-10pm fix. "Cuts it close": use your proposed
wording ("you'd get about N min (ends 6pm)") with a test. For the five hidden inKind buttons, keep the inKind badge and add a
line to their card: "Pay with inKind in the app.""

- **Brugada:** Fri-Sun 2:30-4pm is now Fri-Sat 3-5pm and Sun 4-6pm, from Google's listing, med, no deals. Tue-Thu 4-6pm wasn't
  named, so it keeps its window and Tripadvisor prices, and Google's Monday isn't added. `venues-v2-07-franklin-corr3.json`,
  from `research/franklin/corrections-franklin-corr3.json`.
- **LinQ:** kept at 5-10pm.
- **Arrival wording:** "cuts it close" is now "you'd get about N min (ends 6pm)" (`L.verdictWords`, `L.arrivalMinutesLeft`).
  The 20-minute line is unchanged.
- **Kayne Prime, Moto, Saint Anejo, Virago, Brugada:** new `inkind_app_only`. No inKind button, the badge stays, and the card and
  Surprise me say "Pay with inKind in the app." The desktop Day Grid keeps its K, unlinked. `inkind_url` stays in the data.
- **Images:** `og-preview.png` and the LinkedIn shots not re-taken: none of these changes is in their framing.

## 2026-11-04 — BLOCK-hh-radar-fix35: v2.7, the fresh-eyes fixes

From the fix34 QA report. **TJ's calls, verbatim:** Now list: "Top 20, then Show more". Map tap: "Show just that zone".
Week-specific posts: "Drop badge for this week". Earlier (fix33 follow-up): temporary closures with no reopening date
get open-ended ranges, so the card says "Temporarily closed" with no made-up date.

**A. Data and validator** (`venues-v2-07-franklin-corr2.json`, from `research/franklin/corrections-franklin-corr2.json`;
readings in the thread's `fix35-chrome-20261104.md`)
- **Validator:** every source, `official_site` and `inkind_url` must be an http(s) URL. A null `official_site` stays legal
  on an inKind venue.
- **LinQ:** no source shows the old Friday 4–9pm. The venue's dated posts (Instagram Oct 23 and Oct 2, Facebook Jul 10)
  say 5–10pm, so the window is now Fri 5–10pm with the Oct 23 post's deals, confidence med. `official_site` added.
- **inKind links:** Kayne Prime, Moto, Saint Anejo, Virago and Brugada are all on inKind's roster, Open and selling. The
  roster's own `purchase_page_link` is the link that lands on the generic download page, and no venue page exists to
  point at, so `inkind_url` is unchanged and they stay inKind. Brugada gets a real `last_verified` (2026-11-04).
- **Silo, COA:** Google listings Open with no banner. `official_site` → silogulch.com, coagulch.com.
- **Links:** Connie's → `/backbar`; Tiff's Treats (6) → cookiedelivery.com; Stateside Kitchen → the Hyatt page; Commons Club
  → the new path; Embers → its Instagram page (http fails in Chrome, BRIEF step 8); Vintage Vine 100 → `/happy-hour`, which
  has no content yet, so the window goes to low and keeps its Sep 5 date.
- **JoJo's:** re-researched. Nov 2 post: 2-for-1 beer, 2–5pm, "call to confirm"; no days posted, so its open days; low.
  Hours from the venue's page (Fri–Sat to 11pm, Sun to 8pm).
- **Dos Santos Monday:** starts at 11:00, the restaurant's opening; 7:00–10:30 is the walk-up window (Nashville Guru). **Up-Down
  Wednesday:** already right under the all-day rule, re-confirmed.

**B. Banner and speed**
- The bar says "New to inKind? $25 off your first $50+ meal · I get a credit too", and so does the footer card.
- A tap opens the offer in place: a small panel under the bar with the button and terms. No scrolling. `followRefBar` is
  gone. × dismisses, and so does taking the offer.
- `<link rel="preload">` for venues.json. The Now list draws first and the rest after it can paint. The slim
  venues.json wasn't needed.

**C. Cards, grid, map, closures**
- **Now list:** each section draws its first 20 cards in its current order, then "Show N more" draws the rest in place.
  Headings and counts stay the full number; lunch & specials count within the 20; the expanded state isn't saved.
- **Verify reasons:** every badge has a one-line reason on the card face (`L.verifyInfo`). 32 older windows whose `notes`
  are research prose get a written `verify_reason`. `posted_week` on Noble's (8), Germantown Pub (2) and Streetcar (1), low → med,
  still on the watchlist: no badge in the week and "Posted for the week of Nov 3–9"; after it, the badge and "Posted schedule was for Nov 3–9".
- **Phone Day Grid:** a small K mark after inKind names, a one-line "Key ▾" above the rows, a tapped row's card scrolls into
  view, and "◂ 8am" at the edge for a window that starts left of the axis.
- **Map tap:** from All, selects only that zone (`L.mapTapSelection`); any other state toggles as before.
- **Open-ended closures:** `temp_closed` may omit `to`; then `seen` (a dated source) is required. The card says "Temporarily
  closed". The grid note's count and the Where button now leave out any venue closed on that date, dated ranges too.
  `apply_corrections.py` gains `temp_closed`, plus `annotate`, `venue_set` and `remove_window`; the runbook's manual-edit note is gone.

**D. Polish:** one line under the toggles ("inKind: pay through the app, get bonus credit back."); "Show 0 live now" is disabled;
Surprise me says "from N happy hours that fit your filters"; Food-first and Drink-first tips; the name has its own line, so
card buttons sit in the same place. "Cuts it close" unchanged.

**Docs:** BRIEF step 14, the runbook, the watchlist and the README follow.

**Images:** `og-preview.png` and the four LinkedIn shots re-taken from the live v2.7 site, same framing (bar dismissed; the new line and card layout changed them). Before copies are in the thread's `shots-fix35-20261104/promo/`. The post-03 retake taps Show more first, since Park Cafe is past the top 20.

## 2026-11-04 — BLOCK-hh-radar-fix33: franklin happy hours

v2.6, the seventh and last zone run (BLOCK-hh-radar-v2zone-20261102, ZONE=franklin), with the fix32 notes made
lasting. **All 7 core zones are now done**, so the Day Grid's "Every happy hour so far" line is gone.

- **Leads, new for this zone** (the five Nashville guides list no Franklin venue): built fix27-C1 style, leads only,
  from FranklinIs's happy-hour guides (Franklin, The Factory, Brentwood: 22 + 6 + 11), OpenTable's Franklin
  happy-hour page (12 in Franklin & Brentwood; 4 outer-suburb ones to `outer-skipped.json`), Williamson Scene's
  "Top 10 happy hours in Brentwood" (10), baselocal's Franklin guide (7, from search extracts: the page itself now
  serves baselocal's homepage) and Happy Hopper's Franklin and Brentwood directories (24 + 4, the cards with posted
  deals). Hand-merged to **66 leads**; 5 are inKind (Blue Sushi McEwen, Vintage Vine 100, Saffire, Karrington
  Rowe, Cajun Steamer), so **61 researched**. The paste's FranklinIs link (`?p=296470`) is a 404; its three live
  happy-hour posts were used. Method and counts: `leads/raw/franklin/fetch-log-franklin.md`.
- **Franklin & Brentwood: 61 leads, 33 added, 28 not added.**
  - Not added, by reason: 15 guide not confirmed in 2026; 8 closed / moved (Condado Tacos and Twin Peaks after
    research, plus Curio, Kokomo, The Tin Roof 2, Granite City, Ludlow & Prime and MAFIAoZA's); 5 no happy hour
    found (including Corner Pub - Franklin, whose deals came only from its expired website).
  - Franklin & Brentwood before → after (All): 20 venues (20 inKind) / 20 windows → 53 venues (20 inKind, 33 not)
    / 68 windows.
- **Linked menus, all opened:** Perry's Social Hour insert, Bonefish's Tennessee Social Hour menu (it sets 3-6:30
  daily, replacing the researcher's "4 PM to close" placeholder), Carrabba's Tennessee happy-hour menu (days read,
  not inferred), Twin Peaks' flyer, Brixx's and Sportsman's (Cool Springs) menus (no happy hour), and, in Chrome,
  Mojo's, Mere Bulles', Cheesecake Factory's and Otaku's happy-hour pages.
- **Closure check (TJ's rule, 2026-11-04):** "unclear" on the web plus an open Google listing passes; removal
  needs a dated closure source or Google "Permanently closed" / "Relocated". Two would-be adds were removed:
  Twin Peaks Cool Springs (Williamson Source, June 2026) and Condado Tacos Franklin (Google "Permanently closed").
  The rule is in `BRIEF-closure-check.md` and the runbook.
- **Empty-deals pass:** deals filled for Burger Up, Drake's (both windows), Jonathan's and The Cheesecake Factory;
  Culinary Dropout, Hop House and Otaku stay "Deals not posted".
- **Spot check:** 10/10 (seed 33). Mere Bulles was then set to med (its page is undated).
- **Tooling:** `apply_corrections.py` appends every removal to that zone's `not-added-<zone>.md` (The GreenHouse
  Bar backfilled into South's); `build_leads.js` reads `leads-raw-franklin.json` beside the Nashville leads;
  `hood_zone.js` maps "Franklin", "Cool Springs" and "Brentwood". Three data tests now pick an inKind venue
  explicitly ("1799 Kitchen & Bar Room" now sorts first in the file).
- **Version:** `version.txt`, `APP_VERSION`, `venues.json?v=` and `logic.js?v=` are v2.6 (`logic.js` unchanged).

## 2026-11-04 — BLOCK-hh-radar-fix32: west happy hours

v2.5, the sixth zone run (BLOCK-hh-radar-v2zone-20261102, ZONE=west), with the fix31 notes made lasting.

- **West: 15 leads, 11 added, 4 not added.** 10 are in West (Sylvan Park, The Nations, Belle Meade). AVO (4 City
  Blvd at oneC1TY) is placed in Gulch & Midtown (West End) by its point, with a map-seam exception like E+ROSE's.
  - Not added, by reason: 2 guide not confirmed in 2026 (Sam's Place, Sperry's); 1 closed / moved (Hathorne);
    1 duplicate (Nicky's Coal Fired = inKind Nicky's Coal Fired Pizza, `ik-5323`, same street, similar name).
  - West before → after (All): 10 venues (10 inKind) / 18 windows → 20 venues (10 inKind, 10 not) / 39 windows.
- **Linked menus, all opened:** answer.'s happy-hour PDF (a 2020 menu, so low, and on the watchlist), Lions Share's
  happy-hour PDF (rendered; its prices added), Sportsman's May 2025 menu (ties the daily 2-6 to Belle Meade),
  Maggie's happy-hour graphic (now a venue source, med) and Nicky's menu graphics (no happy-hour section).
- **Closure check, now a standing step (`BRIEF-closure-check.md`; the Chrome pass reads Google's closure banner):**
  none of West's 12 would-be adds was closed (4 open, 8 unclear on the web; all 12 open on Google).
- **Closure backfill:** all 111 non-inKind venues in Downtown, Gulch, East, North and South were checked (3 Sonnet
  agents, then the Google banner for the 62 unclear ones). **None confirmed closed**: 49 open on dated 2026
  evidence; the other 62 show no Google closure banner but have no dated 2026 activity (listed in the fix32
  report). Ramone's has no Google listing of its own (it is inside Mercado).
- **All-day rule (TJ):** an everyday menu the venue itself calls "all day" is an all-day special, not a happy hour.
  Playdate's "$8 all day" windows are now specials (its 2:30-7 BOGO happy hour stays). The GreenHouse Bar
  ("Happy All Day") has no real happy hour left, so it is removed: "all-day menu, no happy hour" (Google still
  lists it open). Prime + Proper and Tailor keep their happy hours and go on the watchlist as hours mismatches.
  These are in `venues-v2-06-west-corr.json`.
- **Empty-deals pass:** AVO stays "Deals not posted" (venue times only; no social or 2026-confirmed guide deals).
- **Spot check:** 9/10 (seed 32). The miss, Maggie's Taco Tuesday at high from an undated page, was fixed to med.
- **Tooling:** the merge warns on "image" / "no extractable text" notes; the geocoder retries with the street
  suffix spelled out; `apply_corrections.py` can set `kind` and remove a venue; the Chrome brief records the
  closure banner; `refresh-watchlist.md` gains an "Hours mismatch" section.
- Before → after (All): 270 venues (159 inKind, 111 not) / 309 windows → **280 venues (159 inKind, 121 not) / 329
  windows**.

## 2026-11-04 — BLOCK-hh-radar-fix31: south happy hours

v2.4, the fifth zone run (BLOCK-hh-radar-v2zone-20261102, ZONE=south), with the fix30 notes made lasting.

- **South: 34 leads, 20 added, 14 not added.** All 20 are in South (12 South, Wedgewood-Houston, Green Hills; none
  placed elsewhere).
  - Not added, by reason: 7 closed / moved (Emery Wood Fired, Josephine, Pancho & Lefty's Cantina, Party Fowl,
    Smokin' Thighs, plus 12 South Taproom & Grill (closed May 2026) and Burger Up (closed Aug 1, 2026), both
    researched as open from their still-live sites and caught by the Chrome hours pass and news); 6 guide not
    confirmed in 2026 (Crows Nest, Edley's Bar-B-Que, Green Hills Grille, Las Palmas, MAFIAoZA's, NashHouse);
    1 no happy hour found (Big Machine Distillery & Tavern). No duplicates. The full list is
    `data-src/refresh-20261102/not-added-south.md`.
  - Already listed in South from an earlier run: M.L. Rose Neighborhood Pub - Melrose (its windows have deals).
  - South before → after (All): 12 venues (11 inKind, 1 not) / 9 windows → 32 venues (11 inKind, 21 not) / 36
    windows.
- **Linked menus, all opened.** 11 menu PDFs and 2 image menus read on the Mac: Bottle Cap (image-only June 2026
  PDF, rendered), North Italia (its Spring 2026 happy-hour PDF, rendered; venue deals replace a guide's), Hearts (its
  happy-hour image; venue deals replace a guide's), Char (matches), and bartaco, Postino, Doughbird and etc. (regular
  menus, no happy-hour section). 12 South Taproom's Tue/Thu/Sun specials were added from its menu page before it
  was found closed.
- **Empty-deals pass:** bartaco and Bastion stay "Deals not posted" (venue times only; no chain page, no
  2026-confirmed guide). Non-inKind happy hours with no deals: 9 → 11.
- **Spot check:** 10/10 (seed 31, 10 random of the 27 new windows: days, times, two prices each, confidence).
- **App:** the Day Grid note's counts agree with their verb ("1 has them other days", "1 has no happy hour at
  all"), via `countVerb()` in logic.js, with a test.
- **Tooling (fix30 notes):** `merge_v2zone.py` refuses research that leaves a menu, PDF or link "not opened" (or
  similar) and any 24:00-or-later time; the briefs say midnight is "00:00"; the runbook adds the PDF render rule;
  `refresh-watchlist.md` lists the week-specific and pre-2026-menu windows for the monthly refresh. The coverage
  text keeps "zone runs from 2026-11-03".
- Map seam: etc. (3790 Bedford Ave, Green Hills) is a named exception; its point sits just inside West.
- Totals: 250 → 270 venues (159 inKind, 111 not), 282 → 309 windows.

## 2026-11-03 — BLOCK-hh-radar-fix30: north happy hours

v2.3, the fourth zone run (BLOCK-hh-radar-v2zone-20261102, ZONE=north), with this zone's empty-deals pass done
before shipping, and a new rule for dated or stale sources.

- **Germantown & North: 16 leads, 14 added, 2 not added.** 13 of the 14 are in North. Nelson's Green Brier
  Distillery (1414 Clinton St, Marathon Village) is placed in Gulch & Midtown (Nashville Yards & North Gulch) by
  its own point.
  - Not added, by reason: 2 no happy hour found (Geist, Monday Night Preservation Co.). No duplicates, no
    guide-only rejections, no closed venues and no map seam warnings. The full list is
    `data-src/refresh-20261102/not-added-north.md`.
  - Already listed in North from the East run, not counted as duplicates: Folk, Turkey and The Wolf Icehouse,
    Cherries and Plane Jane.
  - North before → after (All): 18 venues (14 inKind, 4 not) / 22 windows → 31 venues (14 inKind, 17 not) / 39
    windows.
- **Empty-deals pass (brief steps 11–13), before shipping.** Linked menus read on the Mac fill Sedona Taphouse
  (its 3.17.26 happy-hour PDF: one Mon–Fri 3–6:30 list; the day-by-day column beside it is weekly specials, not
  happy hour), Butchertown Hall (Sun–Fri 4–6 food list), Henrietta Red (its 2026-10-02 beverage book, $2 oysters
  and $10 cocktails) and The Goat (its happy-hour PDF, with food prices). Waldo's all-day Tuesday and Sunday now
  carry the same deals as its daily 3–6, which a 2026-confirmed guide also lists. Still "Deals not posted": Tailor
  (a guide-only entry that names no prices) and Plane Jane ×3 (re-checked; the venue posts times only).
- **Dated or stale sources (brief step 14, new).** A window from a week-specific post, or whose deals come only
  from a pre-2026 venue menu, is low confidence ("Verify before you go"), with a note naming the week or the
  menu's date. Applied to Noble's Kitchen & Beer Hall (East): its 8 windows, still posted for the week of
  Nov 3–9, are now low (`venues-v2-04-north-corr.json`). Lyra was already low with its Spring 2025 menu named.
  New North windows under the rule: Germantown Pub ×2 and Streetcar Taps (week-specific).
- **Spot check:** 10/10 (seed 30, 10 random new windows: days, times and two prices each, plus the confidence rule).
- Totals: 236 → 250 venues (159 inKind, 91 not), 264 → 282 windows. Non-inKind happy hours with no deals: 8 → 9
  (Tailor is the new one).

## 2026-11-03 — BLOCK-hh-radar-fix29: east happy hours

v2.2, the third zone run (BLOCK-hh-radar-v2zone-20261102, ZONE=east), plus a correction for happy hours that
showed no deals (TJ, 2026-11-03: Condado Tacos showed none, but its chain page lists them).

- **East: 31 leads, 19 added, 12 not added.** 14 of the 19 are in East. 5 are placed elsewhere by their own
  point: Folk, Turkey and The Wolf Icehouse, Cherries and Plane Jane in Germantown & North (Dickerson Pike),
  and M.L. Rose Melrose in South (12 South; its pin is from its Google Maps listing, because Nominatim matched
  only the street).
  - Not added, by reason: 7 no happy hour found, 4 guide not confirmed in 2026, 1 closed / moved (Bay 6). The
    full list is `data-src/refresh-20261102/not-added-east.md`. No duplicates and no map seam warnings.
  - East before → after (All): 14 venues (all inKind) / 12 windows → 28 venues (14 inKind, 14 not) / 43
    windows.
- **Empty-deals correction** (`apply_corrections.py`, `research/corr/corrections.json`), applied on top of the
  merged file as `venues-v2-03-east-corr.json`, which is venues.json. 21 non-inKind happy-hour windows had no
  deals (15 in Downtown and Gulch, 6 new in East). 13 now have them:
  - venue sources: 888 (its 08.27.26 happy-hour PDF), Earls ×3 (one happy-hour list for afternoon and late
    night, plus the brunch list), Halls Catch ×3, Puesto ×2, Beyond The Edge (plus a new late-night 11pm–2am
    window from the same menu), and Lyra (its Spring 2025 menu, still linked; low);
  - the chain page: Condado Tacos ("chain-wide Tennessee pricing");
  - a 2026-confirmed guide: Jimmy Kelly's, and Thistle & Rye Mon–Sat. Thistle & Rye's Sunday is now its own
    window, because that guide lists no Sunday happy hour.
  - 8 still show none, now "Deals not posted": Fogg Street Lawn Club, Henley, Plane Jane ×3, Rare Bird,
    Reunion, and Thistle & Rye's Sunday.
- **Brief rules** (`BRIEF-v2zone.md` steps 8–13): `official_site` never null; "all day" and no-listed-days
  rules; a chain's Tennessee page counts as a venue source; linked menus are always opened; guide deals may
  fill in when the venue gives times only. New shared prompt `BRIEF-hours-chrome.md` (never infer a hidden
  row). `merge_v2zone.py` warns on a point outside its zone polygon. `build_leads.js` dedupes against inKind on
  the merge rule and flags look-alike names in `leads/inkind-possible.json`. `RUNBOOK-v2zone.md` holds the
  standing amendments, including the three-round S5 rule.
- **Spot check:** 10 random new East windows: **10/10**. The 22 corrected windows: 20/22 (Earls late night,
  Thistle & Rye's Sunday); both fixed, and the re-check of the 3 changed windows is 3/3.
- **File:** 236 venues (159 inKind, 77 not) and 264 windows (139 inKind, 125 not). `coverage.v2_zones_done` =
  downtown, gulch, east.

## 2026-11-03 — BLOCK-hh-radar-fix28: gulch happy hours

v2.1, the second zone run (BLOCK-hh-radar-v2zone-20261102, ZONE=gulch).

- **Gulch & Midtown: 47 leads, 32 added, 15 not added.** 30 of the 32 are in Gulch & Midtown, and 2 are in
  SoBro (Downtown) by their own address: Tennessee Brew Works and Fogg Street Lawn Club. 48 windows, 46 of them happy hour.
  - Not added, by reason: 6 no happy hour found, 4 guide not confirmed in 2026, 3 closed / moved (Gertie's
    Whiskey Bar, Hopsmith Tavern, Joe Muer Seafood), and 2 duplicates: Bar Mar by José Andrés = ik-14147, and
    Gathre = Antler Bar at Gathre, the same bar at 1810 Broadway. The full list is
    `data-src/refresh-20261102/not-added-gulch.md`.
  - The 6 Downtown leads fix27 placed in Gulch & Midtown were already listed, and weren't researched again.
- **Rare Bird (Downtown addendum),** the late Downtown lead: added as `nv-rare-bird-rooftop-bar-200`, a
  "Golden Hour" Mon–Thu 2–6pm, from the Noelle's own page. It posts no deals. The merge was
  `merge_v2zone.py ... downtown ... --suffix c --addendum`, a new flag for a zone already done. It wrote
  `venues-v2-01-downtown-c.json` and `not-added-downtown-c.md`, and Gulch was merged on top of that file.
- **Hours:** 10 venues had none posted, so they come from their Google listing (med). Antler Bar has none.
- **Spot check:** round 1 was 7/10. STK's $3/$6/$9 tiers are on bites, not drinks. Gumbo Bros' all-day
  Tuesday and Twenty First's reverse-happy-hour days were taken from posted opening hours, and the notes now
  say so. Round 2, on 10 new windows: **10/10**.
- **Fixes:** COA and Silo had no official site, so they now carry the Gulch district listing's links
  (coanashville.com and silonashville.com; both fail SSL today). Silo's address is 920 Division St, not 910.
- **Map:** Brown's Diner (Hillsboro Village, 2102 Blair Blvd) sits just inside the West polygon. Like Jashan,
  it is added to `MAP_SEAM_EXCEPTIONS`; the polygons are unchanged.
- **File:** 217 venues (159 inKind, 58 not) and 222 windows (139 inKind, 83 not). `coverage.v2_zones_done` =
  downtown, gulch.
- **Prices on v2 cards:** the zone brief stores a plain price as a number, and cards showed it bare ("Draft beer
  6"); 55 deals were affected, Downtown's included. `L.dealPriceLabel` now reads a number as dollars ("$6",
  "$4.50"), with a test.
- `APP_VERSION`, `logic.js?v=`, `venues.json?v=` and `version.txt` are v2.1.

## 2026-11-03 — BLOCK-hh-radar-fix27-20261102, follow-up: v2.0.1

TJ, verbatim: "Loosen it, and finish these in this session".

- **Duplicate rule loosened** (`logic.js` `nvDuplicateOf`, used by `validate.js` and `merge_v2zone.py`): a shared
  street address is a duplicate only when the names are similar too (`L.namesSimilar`: after dropping generic
  words such as bar, grill, kitchen, social, the names share at least half the words of the shorter one). The
  same name within 0.15 mi still counts. Tests for both, and for the real Downtown pairs.
- **Downtown re-merged** as `data-src/refresh-20261102/venues-v2-01-downtown-b.json` (the original is kept) and
  installed as venues.json. Stateside Kitchen (Dream Hotel, beside Sushi By Bou) and The Hitchcock (530 Church,
  beside Taste of NY) are in, both on Nashville Guru entries confirmed 2026-10-15 and 2026-08-07. Blue Sushi
  Sake Grill stays out (same street, similar name: ik-8588). Downtown: 25 added, 9 not added.
  File: 184 venues (159 inKind, 25 not), 173 windows (139 inKind, 34 not).
- **Unzoned leads placed** from the address on each venue's own site (`leads/raw/address-overrides.json`, read
  by `build_leads.js`): Rare Bird → Downtown; Antler Bar at Gathre → Gulch & Midtown; Monday Night Preservation
  Co. and Sedona Taphouse → Germantown & North; Game Terminal and Reunion → East. Carne Mare stays unzoned (its
  site is dead). The rebuild also moved Germantown Café and Saint Añejo to the inKind overlap (accents are now
  folded). Leads: Downtown 35, Gulch & Midtown 47, Germantown & North 16, East 31, South 34, West 15, Franklin 0.
- `merge_v2zone.py --suffix b` writes a re-merge beside the original.
- `APP_VERSION`, `logic.js?v=`, `venues.json?v=` and `version.txt`: v2.0.1 (they must move together: a test
  holds version.txt to APP_VERSION, and the update bar compares them).

## 2026-11-03 — BLOCK-hh-radar-fix27-20261102: v2.0, every Nashville happy hour with an inKind toggle

TJ, verbatim (2026-11-02 20:08): "I want to expand the happy hour to be all happy hours in Nashville and be able to
select InKind or all". His picks on the thread's four questions: Scope "The 7 core zones (Recommended)"; default view
"All, renamed (Recommended)"; trust bar "Venue's own source (Recommended)"; timing "All zones this week".

### A. Schema and validation (v2)
- Non-inKind venues: `"inkind": false`, id `nv-<slug>` (lowercased name plus street number, accents folded:
  `L.nvIdFor`), no `inkind_id` / `inkind_url`, `official_site` required, the same hours / hood / zone / address
  fields as inKind venues, at least one `happy_hour` window, `verified_no_hh` false. `schema_version` stays 2.
- Sources on non-inKind windows are typed `{url, kind: venue|social|guide, seen, confirmed}`. inKind venues keep
  their plain URL strings (not converted: 212 strings, and every reader goes through the new `L.sourceUrl`).
- `validate.js` (via `L.validateVenues`) enforces the trust bar on every non-inKind happy hour (a venue or social
  source, or a guide confirmed on or after 2026-01-01); guide-only deals need a note naming the guide and its
  2026 confirmed date; `nv-` ids are unique; no `nv-` venue may duplicate an `ik-` venue (same normalized name
  within 0.15 mi, or the same street address). `coverage` may be `{text, v2_zones_done}`. 11 new tests.

### B. App (v2.0)
- "All" / "inKind only" toggle in the Food-first / Drink-first row (wraps on phones), default All, saved as
  `hhradar-scope`. One function (`L.scopeVenues`) sets `state.venues`; every view reads it. fix24's agreement
  test now runs in both scopes. The footer counts the whole file.
- Non-inKind cards: no inKind badge or button; Deal info opens the window's first venue or social source; the
  grid's K column is blank on desktop.
- Renamed "Nashville Happy Hour Radar" (`<title>`, manifest `name`, README H1; `og:title` already said it). The
  visible header tag "— Nashville inKind" is now "— Nashville". New `og:description`, meta description and
  subtitle: "Live happy hours across Nashville. inKind restaurants are marked: they give you bonus credit."
- The Day Grid's coverage line adds "Every happy hour so far: Downtown. Other areas show inKind restaurants for
  now." in All, from `coverage.v2_zones_done`; it disappears once all 7 zones are done.
- `hours_source` "Google listing YYYY-MM-DD" reads as "Hours from Google listing".
- The measured-on-venues.json tests now measure the file's inKind-only scope, so zone runs don't move them.
- `APP_VERSION`, `logic.js?v=`, `venues.json?v=` and `version.txt`: v2.0.

### C. Leads for the 7 zones
204 leads from five guides (names, neighborhoods, guide URLs and confirmed dates only; no deal text). After
removing 22 that are already inKind venues: Downtown 34, Gulch & Midtown 46, Germantown & North 15, East 29,
South 35, West 15, Franklin & Brentwood **0** (none of the five guides covers it). 1 outer-suburb lead skipped,
7 unplaceable from their text. 1 inKind cross-check item (The Fox Bar & Cocktail Club). The hood rules moved to
`data-src/hood_zone.js`.

### D. Downtown, researched (venues-v2-01-downtown.json)
34 leads: **23 added** (32 happy-hour windows; 25 on the venue's own page, 7 on a 2026-confirmed Nashville Guru
entry), 17 in Downtown and 6 that their own address puts in Gulch & Midtown (Alligator Bar, Earls, Prime + Proper,
The Finch, Puesto, Thistle & Rye). **11 not added**: 4 guide not confirmed in 2026, 3 duplicate an inKind venue
(same street address), 2 closed / moved, 2 no happy hour found. Hours: 16 from the venue's site, 7 from the Google
listing (2026-11-03). Spot check: 8/10, fixed, 8/10, fixed, then 10/10 on a third set of 10.
File: 182 venues (159 inKind, 23 not), 171 windows (139 inKind, 32 not).

## 2026-10-29 — BLOCK-hh-radar-fix25-20261029 (repo cleanup)

The page's footer links this repo and more people now open it, so the current tree was cleaned up for outside
readers. No version bump: the page, `venues.json` and every behavior are unchanged, and `logic.js` changes in
one comment only (its `?v=` is not bumped, since a comment changes nothing a reader runs).

### Removed
- A personal remark of TJ's about his Venmo account, in three places: the README's tip-link section, the v1.13
  entry below and the tip-card comment in `logic.js`. `TIP_URL` and the tip card are unchanged.
- The private feedback Sheet's address from the README. It now says only that responses land in a private Google
  Sheet that only TJ can open. The Form's address (public by design), the UTC timestamp note and the privacy note
  stay.
- The raw inKind pulls: `data-src/inkind-recon-20260905.json` (the 2026-09-05 recon) and
  `data-src/refresh-20261023/inkind-tn-20261023.tsv` (the 2026-10-23 roster of 191 TN locations). Every script and
  research file stays; `build_venues_20260905.py`, `merge_20261023.py` and `merge_20261023b.py` now say at the top
  that they need a fresh pull to re-run, and so does the README's `data-src/` line. The Refresh runbook lists the
  roster's fields instead of pointing at the removed file.
- The README's stale `venmo-qr.svg` line (that file was deleted in v1.17).
- The rest of TJ's answer to question G in the v1 entry, a remark about a tool from another project. Only
  "all the ones possible" stays.

### Added
- A plain-language opening under the README's title: what the radar is, its address, and who built it.

### Not changed, by choice
Git history still holds the old text and both files. This cleanup rewrites no history and was not force-pushed.

## 2026-10-25 — BLOCK-hh-radar-fix24-20261025, data step: TJ's ruling on the C3 leans (venues.json?v=1.24)

TJ, 2026-10-25, verbatim: "Apply the strongest C3 leans as a data fix: Acme Monday hours, Fortuna open Monday, drop the
Detroit Cowboy patio window, ZuZu HH Tue–Fri 5–7pm."

None of these was settled by a 2026-dated source; each is TJ's call on the official pages as read 2026-10-25
(`data-src/refresh-20261023/post_20261025o.py`, `venues-20261025n.json` → `venues-20261025o.json` = `venues.json`).
- **Acme Feed & Seed:** Monday hours 11am–4:30pm → 11am–11pm, the 1st-floor hours the other days use. The Mon–Thu
  4:30–6:30 happy hour is now inside them.
- **Fortuna Italian Steakhouse:** open Monday 4:30–9:30pm (homepage "Daily").
- **The Detroit Cowboy:** the daily 3pm–close patio happy hour (last verified 2026-09-05) is removed. The Mon–Sat
  4–6pm and Sun 3–6pm Golden Hour stay.
- **ZuZu:** happy hour Mon–Fri 4–6pm → Tue–Fri 5–7pm (the official /nashville/ page). Still low confidence, so it
  keeps "Verify before you go".

Validate: outside-hours/closed-day warnings 15 → 10, lint warnings 31 → 22, windows 140 → 139. `venues.json?v=1.24`.
The app is still v1.24 (no code change), so pages already open won't show the update bar; a reload picks it up.

## 2026-10-25 — BLOCK-hh-radar-fix24-20261025: v1.24 (one "Live now" list, no red, hours conflicts re-checked)

TJ, 2026-10-25 14:14, verbatim:

> "something else - i selected downtown and its says live Now (1), .. starting sooon others then two that are all day
> those conflicting and confusing I think.  Also the red is very much looking like an error like Acme - and what would
> that mean hours conflict outside posted hours - I'm not sure people would understand. I think change the color /
> wording or fix anything that would come up that would cause a stop in someones brain"

### Diagnosis
- **D1.** `buildNowSections` filed live all-day windows under "All-day specials", not "Live now". TJ's Downtown at
  Sun 14:14 read "Live now (1)", "Starting soon (3)", "All-day specials (2)". The zone chips counted live *venues*,
  all-day included (Downtown said 3), while the heading and the Where sheet counted live *cards* without all-day (1).
- **D2.** "Hours conflict", "Outside posted hours", "No hours on file" and "Close time assumed" were red badges, and
  the key read "Red: a real problem with the hours". "Closed" in the hours line, "you'd miss it" and the grid's
  "Closed (temporary)" were red too.
- **D3.** `validate.js` lists 11 venues whose deal times fall outside their posted hours or on a posted closed day
  (15 warnings).

### Changes
- **C1: one live list.** `L.nowEntries` files every window the same way: live → "Live now", starting within 2 hours
  → "Starting soon". The "All-day specials" section is gone. The same entries feed the "Live now (N)" heading, the
  Where sheet's "Show N live now" and the zone counts (`L.liveCountsByHood`, one per live card). A test checks on
  the real data that the three agree, for every zone alone, all, and a partly-on zone, at seven times of the week.
  Inside each section happy hours come first, in the section's usual order, then a thin "Lunch & specials" label
  (no count) over the rest. The all-day card's window line now says "All-day special · …"; before, it said only
  "Special". The empty state and Surprise me are unchanged: Surprise me only offers happy hours, and the empty
  state counts the same entries as before.
- **C2: no red, plain words.** The four red badges are gone. A window whose posted hours don't back up the deal
  gets "Verify before you go" (once) and one sentence on the card in the body ink, built from the data by
  `L.hoursCaveat`:
  - "Heads up: posted hours on Mon are 11am–4:30pm, which don't cover this happy hour. Call ahead."
  - "Heads up: posted hours say closed on Mon. Call ahead."
  - "We don't have this venue's hours. Call ahead."
  - "Closing time isn't posted." (a deal "until close" on a day with no posted hours)
  Days with the same hours group with `formatDays`. Past two different groups it reads "on Tue–Fri don't fully
  cover this happy hour". The badge key drops the red row. "Verify before you go" now explains: "Not confirmed
  recently, or the venue's posted hours don't match the deal." "Closed" in the hours line is bold body ink.
  "you'd miss it" is the dim text color, and "Closed (temporary)" on the grid is body ink. The grid's
  count/rows-mismatch guard is a plain badge. `--bad` is now used only by `#fatal` and `.debug-pos` (a test reads
  index.html for it). The grid blocks had no labels since v1.22, so nothing red was left there; the hours band
  shows a block outside the hours.
- **C3: the 11 re-checked.** One web-research pass (sources: venue sites, press, listings). Only NoWhere Special
  had a 2026-dated source with different hours: a Sept 17, 2026 press piece says it opens at 4pm. It disagrees
  with the Google listing read on 2026-10-25, which says 5pm and closed Mondays. Nothing was settled by a 2026
  source, so **no data changed**: `venues.json` and `venues.json?v=1.21` are as they were, and the 11 venues' cards
  show the C2 sentence. The table is in the fix24 report.
- **C4.** v1.24 (`APP_VERSION`, `logic.js?v=1.24`, `version.txt`). Tests 217 → 231.

## 2026-10-25 — BLOCK-hh-radar-fix23-20261025: v1.23 (drive times that match the maps app, phone grid labels)

TJ, 2026-10-25 14:10, verbatim:

> "that works only other fix I can see atm are the drive times - i tested a couple and they are all over esimated by a bit
> - one says 12 - its 3 - two other ones i checked say 20 and they are 9 and 14"

("that works" is about the thread's proposal in the fix22 report: on phones, drop the i/K link columns from grid rows so
names and times get the room.)

### Diagnosis
- **D1.** The drive estimate was 5 min out the door + road / mph × 60 + 5 min to park, with road = crow miles × 1.35 and
  bands of 18 / 24 / 32 mph. TJ's maps app shows driving time only, so the 10 fixed minutes were the gap he saw.
  Back-solved: his "12" is road ~0.6 mi (maps said 3); both "20"s are road ~3.0 mi (maps said 9 and 14).
- **D2.** At 375px the grid's two 44px link columns (i, K) took 88 of the label's 188px. 30 of 40 venue names on SUN
  were cut ("Bag Lady's Fr…"), and the times line wrapped to as many as 5 lines (Two Hands - Nashville).

### Changes
- **C1: drive time only.** The shown number is `1 + road / mph × 60`, with bands of 20 mph (road ≤ 3 mi), 26 mph
  (≤ 8) and 35 mph (beyond). The 1.35 detour factor stays. The monotonic clamp stays, re-derived for the new bands: the
  floors are 10 min at the 3-mile edge and 19.5 at the 8-mile edge, so road 3.0–3.9 mi all read 10 and road
  8.0–10.8 mi all read 19. DOOR_MIN is gone. The arrival clock and the verdict add 5 min to park and walk in
  (`L.arrivalLeadMin`: arrival = now + drive + 5), so "you'd make it" and "cuts it close" stay honest. Walk mode is
  unchanged, with no parking add. The drive line's hover text: "Straight-line estimate of drive time; your maps app
  knows the traffic. Arrival times add 5 min to park." (Walk mode keeps its old hover text, which is about walking.)

  | crow miles | 0.25 | 0.5 | 1 | 2 | 3 | 5 | 8 | 12 | 20 |
  |---|---|---|---|---|---|---|---|---|---|
  | v1.22 min | 11 | 12 | 15 | 19 | 20 | 27 | 30 | 40 | 61 |
  | v1.23 min | 2 | 3 | 5 | 9 | 10 | 17 | 20 | 29 | 47 |

- **C2: phone grid labels.** At the phone breakpoint (`max-width: 599px`, and landscape phones) grid rows drop the i
  and K columns. The label keeps its 55%, so the timeline track is as wide as in v1.22 (153px at 375). The name is
  one line, and the times line is clamped to 2 lines. At 375px on SUN, 2 of 40 names are cut (both
  "Dog Haus - … (Biergarten)"), and no times line runs past 2 lines. A row tap still opens the card, which has both
  Deal info and inKind. Desktop is unchanged: pixel-identical at 1280.
- **C3.** v1.23 (`APP_VERSION`, `logic.js?v=1.23`, `version.txt`). `venues.json?v=1.21` is unchanged: no data changed.

## 2026-10-25 — BLOCK-hh-radar-fix22-20261025: v1.22 (phone Where sheet, no grey cards, honest grid colors, update check)

TJ, 2026-10-25, verbatim:

> 13:09, desktop Day Grid SUN, all zones, every block a navy outline, labels only on some blocks, one reading "5–1":
> "noticed this while I had all the spots loaded."

> 13:30, four Android screenshots (two at 1:31 in DuckDuckGo, footer "v1.13"; a grey JBJ's Nashville NOW card; the open
> Neighborhoods panel, several screens tall): "The one place is greyed out. I'm assuming that it's because I can't make
> it maybe, but that's not clear.  Also the neighborshoods are clunky on the phone. If they could all fit on one line
> that may be slightly better, but I'm open to suggestions for any suggestions including a re engineer to fix it."

> 13:3x, on the thread's options: picked "Where sheet (Recommended)" and "Write it with these".

### Diagnosis
- **D1.** The grey JBJ's card was `.card.muted { opacity: 0.62 }`, set when the window had no deal of the chosen type.
  Food first is the default and the Sat/Sun brunch has only a drink deal. Nothing said why. (`hasDrinkOnly` returned
  true for a window with NO drink deal: the name was backwards.)
- **D2.** In Drink first, food windows got `food drinkmode` and drink-only windows got `drink`, and both drew as the
  light drink fill with a drink border: every happy-hour block looked the same (TJ's all-navy 13:09 shot).
- **D3.** TJ's 1:31 shots were v1.13: DuckDuckGo restored the tab from memory. With no service worker a reload fixes
  it, but a returning visitor had no way to learn the page was stale.
- **D4.** The grid's in-block labels hid whenever a block was too narrow (13 of 37 showed on SUN at 375px), and the
  ones that showed had no am/pm ("5–1").
- **D5.** Five happy-hour windows have no deals (Butterfly, Margaritaville, LinQ, Music Row Bar & Grill, Present Tense);
  their cards said "No deal details published — verify on arrival".

### Changes
- **C1: the Where sheet (phones).** Phones are the two media queries that already showed the folded zone summary:
  `max-width: 599px`, and landscape phones (`max-width: 926px and max-height: 480px`). There the zone row, All/None and
  the Neighborhoods panel are replaced by one line, "📍 Where: <summary> ›", beside the unchanged Map button. The
  summary is `L.whereSummary`: "All of Nashville", "Nothing selected", or the selected zones in zone order with
  " (part)" for a partly-on zone and "+N" after two names. The line opens a bottom sheet (max 85vh, scrolls inside):
  a sticky "Where" header with Done, an All / None row, one row per zone (tri-state checkbox, name, the zone chips'
  count, ▸/▾ on zones with 2+ neighborhoods; partly-on zones open expanded), and a sticky footer button, "Show N live
  now" (the "Live now (N)" heading) or "Show N on <Day>" (the grid's "N venues with happy hours on <Day>"). Taps apply
  live with the same state, storage and functions as the chips. Done, the footer button, the backdrop, Escape and
  Android's Back close it; Back closes it without leaving the page (`L.sheetHistory`: one history entry pushed on
  open, popped by any other close). `role="dialog"`, `aria-modal`, focus moved in and trapped, and returned to the
  Where line on close. Desktop and tablet are unchanged.
- **C2: no grey cards.** `.card.muted` is gone. A window with deals but none of the chosen type carries a badge,
  "Drinks only" (Food first) or "Food only" (Drink first), with a hover/focus note, and it is in the Labels key
  (`L.onlyBadgeFor`). `hasDrinkOnly` is gone (its one caller uses `L.onlyBadgeFor`). `.card.unreachable` ("you'd miss
  it") is the only opacity left on a card.
- **C3: grid colors follow the priority.** `L.gridBlockLook`: Food first, a food deal is filled amber and drinks-only
  is the drink outline (as before); Drink first, a drink deal is filled solid drink blue and food-only is an amber
  outline. A window with no deals is a grey outline in both modes. Specials, lunch and all-day bars are unchanged. The
  legend changes with the mode and lists "Happy hour, deals not posted".
- **C4: times under the venue name.** Each grid row's label has a second line with that day's windows
  (`L.gridRowTimes`): "4:30–6:30pm"; several joined with " · " in start order, specials and lunch tagged
  ("Special 10am–2pm", "Lunch 11am–2pm"); "close" resolved. A time range never breaks across lines. The in-block labels
  and their measuring code are gone; rows grow to fit (min 36px, 45px on phones). `fmtRangeHM` now keeps both am/pm
  on a range past midnight: JBJ's game-day special read "11–2am" and now reads "11am–2am" (cards too).
- **C5: deals not posted.** A window with no deals says "Deals not posted, ask at the bar" (`L.NO_DEALS_TEXT`) on
  its card, in body ink, and on its grid row. Where only one of a row's windows lacks deals, the note names its times
  ("4–6pm: deals not posted, ask at the bar", Butterfly on weekdays).
- **C6: update check.** `version.txt` holds the APP_VERSION string. When the page comes back after 15+ minutes hidden,
  or is restored from the back/forward cache, it fetches `version.txt?t=<now>` with `cache: 'no-store'`; if that is a
  real version string that differs (`L.versionDiffers`), a slim bar says "There’s a newer version of the radar." with
  Refresh. No check on first load, no polling, silent on error. A test fails if `version.txt` and APP_VERSION differ.
  **Pages already open on v1.21 or older don't have this code**, so they will not show the bar; they update on
  their next reload.
- **C7: v1.22.** `APP_VERSION` and `logic.js?v=1.22`; `venues.json?v=1.21` is unchanged (no data change). Tests
  198 → 214.
- **Images.** Re-taken from the live v1.22 site, same framing as fix15/fix21, because they now look different:
  `og-preview.png` (cards carry "Drinks only" badges instead of being dimmed) and LinkedIn `post-01-now` (the Where
  line and the badges), `post-01b-now-zones-open` (now the phone Where sheet, open, "Show 52 live now") and
  `post-02-daygrid` (times under each name, no in-block labels). `post-03-card` is unchanged (the same Park Cafe
  card), so it was not replaced.

## 2026-10-25 — BLOCK-hh-radar-fix21-20261025: v1.21 (last pre-launch tidy)

TJ, 2026-10-25 13:05, verbatim:

> "https://www.facebook.com/BlueCoastBurritoLR/videos/its-taco-tuesday-and-family-night-come-see-us-and-we-will-make-it-rain-tacos/1079845381088367/
> this is what I saw - maybe its better to just leave it off - this is little rock.
> create the next block with this info - thanks. - also good with your suggestions."

The suggestions, from the fix20 review: the dead-hour message should not present a breakfast special as the next happy
hour; "Half-price crepes 50% off" said the discount twice; zone chips with nothing live should show "0" like
neighborhood chips.

- **Data.** `venues.json` = `venues-20261025n.json` byte for byte (md5 9d0e7abdb2486b9fe49652af3099459d), made by
  `post_20261025n.py` from the v1.20 file. Blue Coast Burrito's Tuesday family night is removed from all 7 locations:
  the recent post TJ saw is the Little Rock franchise, and the only Nashville-area source is from Jan 2025. Each is now
  verified no happy hour, with a note saying why. The Authentique's crepe deal reads "All crepes" + "50% off".
  140 windows (was 147). Both files are in `data-src/refresh-20261023/`.
- **C2: the "next" line says what it is.** The NOW empty state names the next happy hour: "No happy hours right now —
  next happy hour: Blue Sushi - 5th & Broadway at 11am (today)." If a lunch or special starts sooner, a second,
  quieter line says so: "Sooner: The Loading Dock's special at 7am" (with the day only when it differs from the happy
  hour's). Same selection and temp-closure rules as before (`L.emptyStateNext`; `L.nextStart` takes `opts.kinds`).
  With no happy hour anywhere, the old fallback messages stand and there is no "Sooner" line.
- **C3: zone chips say 0.** A zone with nothing live shows "0" (and still dims when not selected), the same rule and
  style as the neighborhood chips since v1.20.
- **C4: v1.21.** `APP_VERSION`, `logic.js?v=1.21`, `venues.json?v=1.21`. Tests 194 → 198; the data-coupled tests moved
  with the data: coverage SUN other-days 41 → 34, none 78 → 85, TUE on-day 65 → 58; priced deals 438 → 426, shown
  361 → 349; the `windowLine` "close" case uses Nicky's Monday special instead of Blue Coast Mt. Juliet's Tuesday.
  README coverage counts updated (140 windows; 85 with none; 6 with only a special or lunch).
- **Images.** Re-taken from the live v1.21 site because they now look different: `og-preview.png` (Live now 59 → 52,
  zone and map counts: West 6 → 5, Franklin & Brentwood 9 → 8, Outer suburbs 5 → 0) and LinkedIn `post-01-now`
  (Live now 59 → 52) and `post-01b-now-zones-open` (the same zone counts). `post-02-daygrid` and `post-03-card` are
  unchanged: the same 14 grid rows and the same Park Cafe card, so they were not replaced.

## 2026-10-25 — BLOCK-hh-radar-fix20-20261025: v1.20 (a pre-launch trust pass: deal times as clear as the grid)

TJ, 2026-10-25, verbatim:

> 04:59, three desktop Day Grid screenshots taken Sun ~04:58 while viewing TUE (Blue Coast Burrito - Mount Juliet card
> "Opens 11am" in red with "Tue 5pm–close"; Single Tree BBQ card "Opens 11am" in red; 360 Bistro card "Opens 5pm" in red
> above an hours table showing Tue 11am–9pm): "Look at these screen shots and see if you find anything."

> 05:01: "also look at the times and lack of times for these you might need to really look."

> 05:08: "there was a facebook post where I saw the same blue coast post recently - but I'm not against taking these out.
> - also the text is light on some and darker in others for the actual times in the description. or just not present
> like the lunch special. it should be just as clear on the description as it is on the grid what the times are."

### The QA pass
A fresh-eyes Sonnet pass over v1.19, run as a first-time visitor with no code, found no blockers. Its findings are folded in
below as QA#n: what the page is (QA#1), raw research prose under "Source notes" (QA#2), Drive / Walk / Distance acting
as if they work with location off (QA#3), grid marks with no legend (QA#4), the Day Grid card reporting the real clock
(QA#5), the dead-hour message (QA#7), the README link (QA#10), a hood showing a blank count (QA#11, "Dickerson Pike"),
badges with no explanation (QA#12), the Directions chooser's first-time wording (QA#14) and who reads feedback (QA#16).
QA#9 (QR on phones) was a false positive: it tested a narrow iframe inside desktop Chrome.

### Diagnosis (TJ 04:59)
The Day Grid's inline card computed its hours line from the real clock, not the day it sat under. At 4:58am on a Sunday,
every card under TUE said "Opens 11am" (or "Opens 5pm": 360 Bistro opens at 5pm on Sundays), and "Opens…" was red. A
window that ends at "close" was printed as the word "close". The day and time of a deal were in three places in three
looks: a green lunch line under the name, a small grey schedule line in the expanded card only, and the card's status.

### Changes
- **C1: what this is.** One subtitle line under the title at every width: "Live happy hours at Nashville restaurants on
  inKind, the dining app that gives you bonus credit." Below 600px " — Nashville inKind" is dropped, so the title is
  never cut; on a landscape phone the subtitle takes its own short row.
- **C2: deal times as clear as the grid.** `L.windowLine(venue, win)` prints "Happy hour · Mon–Fri 4–6pm · bar only" on
  every card, in every view, directly above that window's deals, in the deal text's own colour and weight. Lunch and
  specials use the same place ("Lunch special · Tue–Fri 11am–2pm · dine-in only", "Special · Tue 5–8:30pm"). The green
  lunch line and the grey schedule line are gone.
- **C3: "close" resolved.** `L.windowTimeLabel` prints the real close when every day of the window closes at the same
  time ("5–8:30pm", "9pm–2am"), otherwise "11am until close"; no hours on file never invents one. The "other days"
  list, the Day Grid card and the grid's block labels use it too. `lastCloseMinutes` now reads a range ending past
  midnight ("17:00"–"00:00") as the day's last close; it used to lose to a 3pm lunch close. No current venue hit that.
- **C4: the Day Grid card describes the selected day.** `L.dayHoursStatus`: "Tue: open 11am–9pm", "Tue: closed",
  "Tue: closed (temporary)". Its status reads "Tue 5–8:30pm". Only NOW shows live status. "Opens…" and "Closed 3–5pm ·
  reopens 5pm" are no longer red; red is kept for closed today, hours conflicts and outside posted hours.
- **C5: times on the grid.** A block prints its times ("4:30–6:30") when the label fits inside it, otherwise nothing.
  Other-day blocks were already drawn exactly like today's (only today has the now line), so nothing changed there.
- **C6: a legend.** Under the grid, one row: happy hour (food), happy hour (drink only), special, all-day special,
  lunch, open hours, hours not confirmed, now. The swatches use the grid's own classes. In drink-first mode, food and
  drink happy hours share one look, so the legend shows one "Happy hour" entry.
- **C7: location-dependent controls.** With no position, Drive / Walk and the Distance sort show "needs location" and
  are not shown as selected (Time is, since that is the order in force). Choosing one shows "Drive and walk times need
  your location." or "Distance sort needs your location." with Ask again. The choice is kept and applies as soon as a
  position arrives.
- **C8: plain-language source notes.** "Source notes" shows "Checked on <host of first source> · <last_verified>"
  (`L.sourceNoteLines`), plus "Sources disagree — check before you go" when the venue has disagreements. The research
  prose stays in the data and is not rendered. Reader notes on lunch windows show as before.
- **C9: badges.** Unverified and Verify before you go are one "Verify before you go" (dashed, not red). Every badge
  explains itself on hover or focus, and a one-line key ("Labels:") sits under the NOW list and the Day Grid legend.
  "HH info" is "Deal info".
- **C10: counts and labels.** A partly-on zone's chip count and the map's "N live" count only the ticked
  neighborhoods (`L.zoneCountFor`). The Neighborhoods group controls read "Select all" / "Clear". A neighborhood with
  a happy hour but none on now shows "0", never a blank (chips and the under-map labels).
- **C11: small ones.** The dead-hour message says "today" when the next start is today and adds "See the Day Grid".
  The footer README link opens https://github.com/cumberlandworks/hh-radar#readme in a new tab. The Directions
  chooser asks "Which maps app should open directions?" and says the pick is used for every address from then on. The
  feedback box says "Notes go to TJ, the person who built this."
- **C12: data.** `venues.json` = `venues-20261025m.json` byte for byte (md5 5bdd0695fb853845e03cccfc3d021d61), made by
  `post_20261025m.py` from the v1.19 file. Research leftovers are removed from 4 deal texts (360 Bistro, Pins, The
  Authentique, Germantown Cafe). 51 North's two wordings of one deal are now one. Slim & Husky's "$12 Tuesday" is
  removed (Antioch, Buchanan; the source never says what $12 covers). Blue Coast's Tuesday family night is kept on all
  7, with a note of TJ's recent Facebook sighting. 147 windows (was 149). Both files are in `data-src/refresh-20261023/`.
- **C13: v1.20.** `APP_VERSION`, `logic.js?v=1.20`, `venues.json?v=1.20`. og-preview.png and the four LinkedIn shots
  re-taken from the live site. Tests 187 → 194; the two data-coupled counts moved with the data (coverage 76 → 78 none;
  priced deals 440 → 438, shown 360 → 361).

## 2026-10-25 — BLOCK-hh-radar-fix19-20261025: v1.19 (zone chips with three clear states, one neighborhood picker)

TJ, 2026-10-25, verbatim:

> 04:33, desktop dark screenshot (only West filled in the zone row, every other zone outlined, while the open
> Neighborhoods panel showed groups for Downtown, Gulch & Midtown, Germantown & North, East, South, West and Franklin &
> Brentwood): "not quite looking right here. Also neighborhoods where its at isn't intuitive for the users like just
> clicking on the button with Brentwood/Franklin on the map if you deslect one on the map the zone greys out"

> 04:37, on the thread's mockup (filled / "2 of 4" partial / outline zone chips; the Neighborhoods panel as the only
> picker): "lets try that - likely this wont come, up - just trying to make sure we do a full qa before Monday"

### Diagnosis
A zone with some but not all of its neighborhoods ticked was drawn as a 1px dashed outline. An unticked zone was a 1px
solid outline. Neither had a fill, so at a glance (and in dark mode especially) the two read as one look, and the zone
row contradicted the panel. The Franklin & Brentwood / Outer suburbs chips under the map were a second picker on the
same selection, so unticking Brentwood there quietly turned Franklin & Brentwood partial.

### Changes
- **C1: three zone-chip looks.** `L.zoneChipState(selection, visibleHoods)` gives `all` / `some` / `none` plus
  `on`/`of`, over the zone's visible hoods (the ones with a happy hour, v1.16). All: filled in the zone colour with a
  check, as before. Some: a light tint of the zone colour, the filled look's zone-colour border, no check, and an
  "n of m" badge; `aria-pressed="mixed"`. None: outline only, as before. A zone with one visible hood (Outer suburbs:
  Murfreesboro) is only ever all or none. A tap goes none → all, some → all, all → none (`L.zoneTapTarget`,
  `L.applyZoneTap`, pure). The "Zones:" summary names a partial zone with its count ("Downtown 2 of 4"), and its "+N"
  now sits outside the part that gets cut short on a phone. The map shades a zone 0.55 (all), 0.30 (some) or 0.12
  (none). A zone with some neighborhoods ticked no longer dims when it has nothing live, so its label keeps its contrast.
  Label contrast for "some", every hue: light 13.25–15.60:1, dark 8.33–12.52:1; the badge 4.71–12.24:1.
- **C2: one neighborhood picker.** The Neighborhoods panel is the only place hoods are toggled. Each group heading has
  an "all" control (`L.hoodGroupControlLabel`): it turns the zone's visible hoods on, and once they are all on it reads
  "none" and turns them off. A zone turned off that way leaves the panel, like any unselected zone. Groups show for
  zones in state all or some, in zone order, Franklin & Brentwood and Outer suburbs included. Under the map, those two
  lists are now plain labels with counts: not buttons, no hover or focus state, not in the tab order.
- **C3: QA.** 375 and 1280, light and dark, storage cleared: All; None; one zone; TJ's 04:33 state rebuilt; a "some" zone
  tapped to all and then to none; a group's all/none control; a reload. In each, the zone row, the panel, the Zones
  summary, the map and the NOW list were checked against each other in the browser, and all agreed.
- **C4: v1.19.** `APP_VERSION`, `logic.js?v=1.19`, `venues.json?v=1.19`. `og-preview.png` re-taken (same framing as
  v1.18), because the suburb chips under its map are now labels. Tests 183 → 187.

## 2026-10-25 — BLOCK-hh-radar-fix18-20261025: v1.18 (a real Neighborhoods panel, full schedules in "other days", neutral "tap")

TJ, 2026-10-25, verbatim:

> 03:59, desktop NOW screenshot (Germantown & North, East, South, Franklin & Brentwood selected; one hood row shown, for
> Germantown & North): "a couple of related things I found when testing. the neighborhoods only show for the last zone
> selected and they only show up if you hit the tiny dot next to the zone."

> 04:04, Day Grid screenshot (East selected, but the GULCH & MIDTOWN hood row still showing): "does it also fix this - I
> hit guluch - then chip - delesected and hit east they still show up"

> 04:07, Day Grid Sat, East selected, the "4 have them other days" list open, each venue with ONE day: "this does not
> seem right either since they seem to have happy hours on other days."

### Changes
- **C1: the Neighborhoods panel.** The ▸ carets on the zone chips are gone; a zone chip is a plain toggle again. One
  "Neighborhoods ▾/▴" action button sits after All / None. Open, it shows a panel under the zone row with one group per
  *selected* zone (any of its hoods selected), in zone order, headed by the zone name, holding that zone's hood chips
  (only hoods with a happy hour, as in v1.16). The groups come from `L.hoodPanelGroups(selection, L.chipHoodsByZone(venues))`
  on every render and are never stored, so deselecting a zone drops its group at once and selecting one adds it. This
  is what fixes TJ's 04:04 case: the old strip showed one remembered `expandedZone`, which deselecting never cleared.
  With nothing selected the panel says "Select a zone to see its neighborhoods." Closed by default; open/closed is
  remembered per browser (`hhradar-hoods-open`, try/catch). The Franklin & Brentwood / Outer suburbs chips under the
  map are unchanged.
  - Phones: with every zone selected the panel's chips are ~829px tall, more than a 812px screen. Below 600px (and on
    landscape phones) it stops at 55vh (447px at 812) and scrolls inside.
  - The zone row now wraps at every width. Its one-line rule (v1.4) was for carets that grew inside the row; v1.17 was
    already 1257px wide in a 1248px row at 1280, and pushed All/None ~400px off-screen at 900–1024. The new button made
    it worse, so the row wraps; All / None / Neighborhoods sit right-aligned on the next line when they don't fit.
- **C2: full schedules in "other days".** Each venue in the list shows its whole schedule (`L.venueScheduleParts`, the
  page's time style via `formatDays`), several windows joined with " · ". The count includes every window kind
  (`hasIntervalOn` reads them all), so specials and lunch are listed too, after the happy hours, with a small
  "special"/"lunch" tag. East on Saturday: Pearl Diver "Mon–Fri 4–6pm · Wed 4pm–close SPECIAL", The Amsterdamian
  "Tue–Fri 5–7pm", The Authentique "Tue–Thu 5–6:30pm · Wed 5pm–close SPECIAL", Two Ten Jack "Mon–Thu 4–6pm". Names
  never break; a schedule too long to sit beside its name drops to its own line. `fmtHM`, `fmtRangeHM` and
  `windowWhenLabel` moved into logic.js so the list and the cards share them.
- **C3: neutral "tap".** Every user-facing "tap":

  | Where | Before | After |
  |---|---|---|
  | Save for later status | … waiting. Tap Send when you're ready. | … waiting. Send when you're ready. |
  | Arrival verdict tooltip | Straight-line estimate — tap the address for a real ETA | Straight-line estimate — select the address for a real ETA |
  | Settings, maps app not set | Not set yet — the first time you tap an address, this app will ask. | Not set yet — the first time you open directions, this app will ask. |
  | "What gets sent with a note" | … the last place you tapped, … | … the last place you selected, … |

  The fourth was not in the block's list. A new test fails on any user-facing "tap"/"taps"/"tapped"/"tapping".
- **C4: v1.18.** `APP_VERSION`, `logic.js?v=1.18`, `venues.json?v=1.18`. `og-preview.png` re-taken (same framing as
  v1.16: 1440 CSS at DPR 0.833, light, `?now=2026-10-27T17:30`, location prompt unanswered), because its zone row
  changed visibly: no carets, a Neighborhoods button. Tests 175 → 183.

## 2026-10-25 — BLOCK-hh-radar-fix17-20261025: v1.17 (device-neutral wording, Surprise me refresh, one QR, Downtown outline)

TJ, 2026-10-25, verbatim:

> 03:49, quoting the feedback box ("Like something? Want something? Found something broken? Tell us — no account
> needed. Notes stay on this phone until you send them.") with a desktop NOW screenshot (zones Downtown, Gulch & Midtown,
> Germantown & North selected; the Surprise me card reading "Nothing later in this filter. Select more zones and try
> again." while the NOW line said "next: JBJ's Nashville at 10am (Sunday)"): "Two things this assumes phone - the may be
> using a computer - likely phone, but who knows. Also the Surprise me seems to not operate correctly if you have no zones
> selected and then select a zone after."

> 03:53, with a desktop screenshot of the referral and tip cards, each with a QR: "the qr codes don't show up on my phone
> which is fine - but they are right next to each other here and I'm wondering if that's odd and if it would be a good
> idea to allow users to hide one or both /all"

> 03:55, on the thread's answer (keep the referral QR with a caption, drop the Venmo QR, no hide controls): "I agree with
> that - one QR code - dont hide"

### Changes
- **C1: device-neutral wording.** Every user-facing "this phone" is gone. Where the text is about browser storage, it
  now says "in this browser":

  | Where | Before | After |
  |---|---|---|
  | Feedback intro | Notes stay on this phone until you send them. | Notes stay in this browser until you send them. |
  | Save for later status | Saved on this phone — N notes waiting. … | Saved in this browser — N notes waiting. … |
  | Send failed status | Kept on this phone — try again when you're online. | Kept in this browser — try again when you're online. |
  | Directions chooser note (iOS/Android) | … Remembered on this phone — change it under Settings. | … Remembered in this browser — change it under Settings. |

  The desktop branch of that last note already said "Remembered in this browser". The phone-only Directions logic is
  unchanged. Code comments still say "phone" where they mean one. A new test fails if a user-facing "this phone" or
  "your phone" comes back.
- **C2: Surprise me follows the filters.** The card was already redrawn on every filter change, and its pools were
  recomputed, but the pick was kept from the moment it was drawn. So an empty card ("Nothing later in this filter")
  stayed empty after zones were selected. `L.refreshSurprise` now runs on every render of the card. A pick that is
  still in its (Food/Drink-filtered) pool stays, with a fresh pool size. A pick that has left the pool is replaced, and
  Now/Later stays as chosen. An empty card has no pick the reader chose, so it re-opens by the 🎲 rule: Now if anything
  is on, otherwise Later. Zones, neighborhood chips, Food/Drink and Drive/Walk all re-render, so they all refresh it. TJ's steps at
  `?now=2026-10-25T03:48` (Sunday): None → Surprise me gives the empty card; selecting Downtown, Gulch & Midtown and
  Germantown & North gives a Later pick from 13 candidates. In the check run that was The Southern Steak & Oyster,
  3pm–5pm, SoBro. `pickSurprise`'s Food/Drink pool is now its own helper (`surpriseDrawPool`) so the two share it.
- **C3: one QR.** On desktop the referral QR now has a "Scan for $25 off" caption under it. The tip card has no QR
  on any platform. `venmo-qr.svg` is deleted, `tipSectionHtml(url)` drops its platform argument, and the "@Tjwhite-"
  link stays. There are no hide controls.
- **C4: plain Downtown outline.** The notch's inner vertex `[36.1537, -86.7724]` is removed from `downtown` and from
  `gulch`, which mirrors it, so the shared edge runs straight from `[36.1531, -86.7778]` to `[36.1573, -86.7757]`.
  Nothing else was redrawn. koshō and The Herban Perk & Pantry now sit inside Downtown, so their two
  `MAP_SEAM_EXCEPTIONS` entries are dropped. The containment tests pass without them, and no other venue moved into a foreign
  polygon. Exceptions left: LinQ Social Kitchen, Chateau West, E+ROSE - OneC1ty, Jashan.
- **C5:** v1.17 (`APP_VERSION`, `logic.js?v=1.17`, `venues.json?v=1.17`). There are no og or LinkedIn retakes. The
  og image does show the map, but at that size the removed notch is about 3 px.

### Tests
`node --test` 175/175 (was 169). The tip tests now check for no QR and that `venmo-qr.svg` is absent, and the two
notch exceptions are gone. New tests: `refreshSurprise` (dismissed, kept, replaced or mode kept, empty re-open, and
TJ's Sunday 03:48 steps against the real data, which include Blue Sushi 5th & Broadway's noon window in the Later
pool) and no user-facing "this phone".

## 2026-10-25 — BLOCK-hh-radar-fix16-20261025: v1.16 (finer neighborhoods, action-button style, fresh link preview)

TJ, 2026-10-25, verbatim:

> ~03:28, on the thread's proposal (fresh link preview + a separate style for All/None/Surprise me/Zones): "Yes - South
> has three distinct areas - , but I know Nashville has more and some people would care about their neighborhood being
> represented - I think it would be good to break those up as well."

> ~03:37: "Ocean Prime is in Nashville Yards"

> ~03:40, with a v1.15 Day Grid screenshot (South's hood chips; under the map, Outer suburbs' Gallatin, Dickson and
> Lewisburg drawn checked/filled with no count): "also split looks good - keep them separate if they actually have happy
> hours. - some of the outer cities show up like they may have something, but they don't"

### Findings (thread)
- Hoods were set by the nearest of a few centroids, and 7 venues were misfiled: Jashan and True Food Kitchen as
  12 South, E+ROSE 12South as Berry Hill, Chateau West as Sylvan Park, Gregorys Opry Mills as East Nashville, and
  koshō and The Herban Perk as The Gulch. The thread set every core venue's hood by hand from its street address.
- Ocean Prime's inKind map point was about 3 mi north of the restaurant (Nashville Yards, 990 Signal Crossing). Its
  lat/lon moved to 36.1592, -86.7858 (approximate).

### Data
`venues.json` is `data-src/refresh-20261023/venues-20261025l.json` byte for byte (md5 397787f0…, 159 venues, 149
windows), written by `post_20261025l.py`, which also wrote `hoods-v2.json` (zone → ordered hoods, each with its venue
count and a centroid = the mean of its venues). Against v1.15 only `hood`, `neighborhood` and `zone` changed on
venues, plus Ocean Prime's `lat`, `lon` and `notes`. The 8 zones are unchanged. There are 36 hoods now: 25 core,
Brentwood and Franklin/Cool Springs, the 8 outer towns, and Donelson & Opry Mills. Zone moves: Chateau West, E+ROSE
OneC1ty and Jashan go to Gulch & Midtown; koshō and The Herban Perk go to Downtown; Gregorys Opry Mills goes to Outer
suburbs.

### Changes
- **C1: neighborhoods.** `ZONES` carries hoods-v2.json's lists in its order:
  - Downtown: Lower Broadway, Downtown & Printers Alley, SoBro, Rutledge Hill & Rolling Mill Hill
  - Gulch & Midtown: The Gulch, Nashville Yards & North Gulch, Midtown & Music Row, Hillsboro Village & Belmont, West End
  - Germantown & North: Germantown, Buchanan Arts District & North Nashville, Dickerson Pike
  - East: Five Points & Main Street, Gallatin Avenue & Eastwood, Inglewood & Riverside, East Bank & Fesslers
  - South: 12 South, Wedgewood-Houston, Berry Hill, Green Hills
  - West: Sylvan Park, The Nations, West Nashville & White Bridge, Belle Meade, Bellevue
  - Outer suburbs: the 8 towns as before, plus Donelson & Opry Mills

  `NEIGHBORHOOD_CENTROIDS` holds hoods-v2.json's centroids for the core hoods, the unchanged suburb ones, and Donelson &
  Opry Mills. `CENTROID_RENAME` is gone, since every hood now has a centroid under its own name.
  `data-src/assign_hood_zone.js` drops the aliases that only pointed at the old names, and it never recomputes a
  valid hood. A chip shows a short name ("Printers Alley", "Nashville Yards", "Buchanan & North", "WeHo", ...), and
  its title and accessible name are the full hood. On phones the strip's zone label takes its own line, so the chips
  wrap in two even rows at 375px. The map polygons are unchanged. Five more dots now fall outside their own zone's
  polygon, and each is a named exception in `MAP_SEAM_EXCEPTIONS` (tests): koshō and The Herban Perk (Downtown, in
  the Gulch notch), Chateau West and E+ROSE OneC1ty (Gulch & Midtown, inside West), and Jashan (Gulch & Midtown,
  inside South). LinQ stays one, as Rutledge Hill. README: hoods are set by address when a venue is added, and
  `nearestNeighborhood` is only a fallback.
- **C1b: a neighborhood chip only where there is a happy hour.** A hood gets a chip (in the strip under a zone, and
  under the map for Franklin & Brentwood and Outer suburbs) only if at least one of its venues has a `happy_hour`
  window. This is computed from the data at load. Today 12 hoods have no chip: East Bank & Fesslers, Inglewood &
  Riverside, West End, West Nashville & White Bridge, Antioch/Hermitage, Dickson, Donelson & Opry Mills, Gallatin,
  Hendersonville, Lewisburg, Mt. Juliet and Smyrna. Under the map, Outer suburbs now shows only Murfreesboro. A hidden
  hood follows its zone: it is selected exactly when all of that zone's chips are, so its venues show whenever the
  zone is selected. A saved selection that names a hidden hood is ignored. Zone pills, their counts and the map are
  as before. A hood chip can't show as selected while its zone is deselected (checked for every zone at 375px).
- **C2: action buttons.** All, None, Surprise me, "Zones: … · edit/done" and Map (both of them) are actions, not
  toggles. They get their own quiet style, `.pill.action`: a neutral fill, the body ink at normal weight, no check and
  no amber. Map no longer turns amber when the map is open; it reports `aria-expanded`.

  | | Light | Dark |
  |---|---|---|
  | Fill | `#dcd8cf` | `#2b3550` |
  | Fill vs page | 1.30:1 | 1.51:1 |
  | Label on fill | 12.49:1 | 10.65:1 |
- **C3:** `og-preview.png` re-taken: 1200x627, light theme, real NOW view at `?now=2026-10-27T17:30`, the v1.12
  framing (1440x752.4 CSS at DPR 0.833), storage cleared and the referral bar dismissed. Same URL and tags.
- **C4:** the four LinkedIn shots in `~/Documents/Claude-Other-Projects/hh-radar/linkedin-20261025/` were re-taken from
  the live site (outside the repo). `post-01b` also has Downtown's neighborhood chips open.
- **C5:** v1.16 (`APP_VERSION`, `logic.js?v=1.16`, `venues.json?v=1.16`).

### Tests
`node --test` 169/169 (was 167). These data-coupled tests changed: the hood-key list (21 → 36), the zone membership
count, `zoneOf` examples, the two `deserializeHoodSelection` tests (the old 'Midtown' key is now unknown and drops),
the v2 validator fixture's hood, and `MAP_SEAM_EXCEPTIONS` (1 → 6). New tests: the `ZONES` core lists equal
hoods-v2.json, and every hood except Dickson and Lewisburg has exactly one centroid.

## 2026-10-25 — BLOCK-hh-radar-fix15-20261025: v1.15 (data tidy, bar closes on tap, clear selected states)

TJ, 2026-10-25, verbatim:

> 03:04 CDT, with a dark-theme desktop screenshot of the NOW view (zone chips Downtown and Gulch & Midtown selected,
> the rest not): "The selections are very light - you can barely tell if you've clicked them or not"

> ~03:10: "I want to post a screen shot + it would be nice if you click on the link on the top when you scroll back up
> its gone instead of still having to hit x"

### Thread rulings on the fix14 report
- "Outside posted hours" on NoWhere Special, LinQ, Acme Feed & Seed and The Side Piece stays. It is the honest signal
  (a venue's own happy-hour page against its Google opening time). No data or code change.
- The stale `hours_notes` and the old "Data generated" date are fixed in data (below).

### Data
`venues.json` is `data-src/refresh-20261023/venues-20261025k.json` byte for byte (159 venues, 149 windows).
`post_20261025k.py` removes `hours_notes` from the 40 venues whose hours now come from the 2026-10-25 Google pass.
Those notes described the old source ("No hours found", "OpenTable used", ...). Acme Feed & Seed keeps its note,
which the pass wrote. Chateau West and Salvo's Mt. Juliet keep the notes TJ's own checks wrote (their hours come from
their sites, so the rule never reached them). Top-level `generated` goes from 2026-10-23 to 2026-10-25, so the
footer now says "Data generated 2026-10-25". Nothing else changed. No test pinned a removed note.

### Changes
- **C2: the bar closes on tap.** Tapping the bar's text still scrolls to the referral card and rings it, and now it
  also dismisses the bar. It writes the same `hhradar-refbar-dismissed` key, through the same guarded storage, and
  hides the bar before the scroll starts. So the bar is not there when the reader scrolls back up, or on the next
  visit. With storage blocked, the bar hides for this visit and shows again next time. The × works as before. The
  new `followRefBar(storage, hideBar, goToCard)` in logic.js does the tap path.
- **C5: selected states you can see.** Every toggle is now filled when it is on and outline-only when it is off:
  zone chips, neighborhood chips (the zone strip and the suburb chips under the map), Food-first / Drink-first,
  Drive / Walk, the Day Grid day pills, the Time / Distance / Name sort pills, and the Map and nav-app pills. Now /
  Day Grid is unchanged.
  - **Selected:** the page amber with the "Now" tab's dark ink. Zone and neighborhood chips use their zone's own
    hue instead: `hsl(hue, 58%, 32%)` with white text in light, and `hsl(hue, 58%, 65%)` with dark ink in dark.
    They also show a ✓ in place of the colour dot.
  - **Unselected:** transparent, a visible 1px outline (`--pill-line`), dim label.
  - A zone with nothing live now dims only while unselected.
  - A zone with some of its neighborhoods selected keeps its dashed outline.

  Measured from computed styles at 1280px (headless Chrome), with alpha composited over the real background. The
  zone chips are the minimum over all 8 hues, all selected at once. The neighborhood chips are Gulch & Midtown's
  strip and Brentwood under the map.

  | Toggle | Light: fill vs unselected bg | Light: label on fill | Dark: fill vs unselected bg | Dark: label on fill |
  |---|---|---|---|---|
  | Zone chips (min of 8 hues) | 4.32:1 (was 1.21) | 4.71:1 | 4.87:1 (was 1.15) | 4.87:1 |
  | Neighborhood chips, zone strip | 9.77:1 (was 1.49) | 10.66:1 | 5.45:1 (was 1.19) | 5.45:1 |
  | Neighborhood chips, under the map | 12.24:1 (was 1.54) | 12.24:1 | 4.46:1 (was 1.15) | 4.87:1 |
  | Food-first / Drink-first | 3.07:1 (was 1.40) | 5.55:1 | 9.08:1 (was 1.29) | 9.17:1 |
  | Drive / Walk | 3.07:1 (was 1.40) | 5.55:1 | 9.08:1 (was 1.29) | 9.17:1 |
  | Day Grid day pills | 3.07:1 (was 1.40) | 5.55:1 | 9.08:1 (was 1.29) | 9.17:1 |
  | Sort pills | 3.07:1 (was 1.40) | 5.55:1 | 9.08:1 (was 1.29) | 9.17:1 |

  The targets were at least 3:1 for the fill and at least 4.5:1 for the label. Every row meets both. Light amber at
  3.07:1 is the closest to the line. It is the same amber as the "Now" tab.
- **C4:** v1.15 (`APP_VERSION`, `logic.js?v=1.15`, `venues.json?v=1.15`).

### Tests
`node --test`: 167/167 (164 plus 3 new tests):
- the tap path writes the key, hides the bar, then goes to the card;
- blocked or missing storage still hides the bar and goes to the card;
- index.html wires the bar text through `L.followRefBar` and × through `L.dismissRefBar`.

`node validate.js venues.json`: OK, with 31 lint warnings (unchanged).

## 2026-10-25 — BLOCK-hh-radar-fix14-20261025: v1.14 (browser-checked hours + happy hours, referral bar and card)

TJ, 2026-10-25, verbatim:

> 01:34 CDT: "What I'm thinking about now is any locations that aren't confirmed for hours, ones that don't have happy
> hours confirmed, and that the bottom section that has the referral doesn't stand out to a user scrolling at all imo.
> It doesn't need to be flashing. But I'm up for suggestions to get people to see it... Maybe even a bar on top as well
> if that's not too intrusive."

> 01:56: "A and C seem right being able to close it feels good - Also after seeing this here I'm thinking Enjoying the
> radar vs Like may be better sense they could tip after using it for a bit." / "Also browser is approved as long its its
> sonnet."

(A = a thin dismissible bar at the top; C = the referral footer card tinted, with a real button.)

> 02:28, with screenshots of chateauwestrestaurant.com/contact, salvopizza.com/mt-juliet and Google's panel for The
> Urban Perk: "tell me if this hellps"

> 02:37, two screenshots of kanebrownsonbroadway.com (home page hours; the /happenings/ Monday Industry Night flyer).

> 02:38: "google search has Industry night starts at 8, but Im not sure if that should be added since most of my
> network wont be industry people and its different from the rest."

> 02:48: "looking at both of those sites and images on google it doesn't appear that either have a happy hour"
> (Chateau West, Legendary Wings).

### Data
`venues.json` is `data-src/refresh-20261023/venues-20261025j.json` byte for byte (159 venues, 149 windows). A Sonnet
browser pass in TJ's Chrome on 2026-10-25 read Google business-listing hours and venue sites for 55 venues;
`post_20261025g.py` folds it in (its docstring lists every ruling), then `h`, `i` and `j` apply TJ's own checks.
- **Hours.** 43 venues took Google-listing hours (high/med; Acme Feed & Seed low because Google and its site
  disagree). Not taken: the six Tiff's Treats (a shared brand delivery panel or another store's panel) and both
  Bad-Ass Breakfast Burritos (Uber Eats delivery hours). Chateau West and Salvo's Mt. Juliet then took their own
  sites' hours over Google's (h), and Kane Brown's its site's Mon–Wed 11am–2am, Thu–Sun 10am–2am (i). Unconfirmed
  hours drop from 43 to 4; no hours from 8 to 5.
- **Happy hours added** (11 windows at 7 venues): NoWhere Special, Bakersfield, Bungalow 10 (five day-specific
  windows), Butterfly, Margaritaville, Noir (low; sources disagree), LinQ (Friday only, low). Not added: LinQ's
  Tuesday (the day was inferred from a file name) and Jar 10 (the only source was a "Jar Cocktail Club" post, possibly
  another business).
- **Verified no happy hour:** Salvo's Mt. Juliet and The Urban Perk (a coffee shop, 7:45am–2:30pm, Google matches)
  (h); Kane Brown's (i; its Monday Industry Night for service-industry workers is left off and only noted); Chateau
  West and Legendary Wings (j). "Not checked yet" goes from 10 to 0.
- **Known effect:** The Southern Steak & Oyster's Google hours are 11am–9pm, so its 3–5pm happy hour is no longer
  outside posted hours.
- Copied to `data-src/refresh-20261023/`: `post_20261025{g,h,i,j}.py`, `venues-20261025{g,h,i,j}.json`,
  `research/browser-pass.json`, `inputs/browser-pass.json`.

### Changes
- **C2 — referral bar (TJ pick A).** A thin amber-tinted bar above the header: "New to inKind? $25 off your first
  $50+ meal →" and a × (44px, aria-label "Dismiss"). One line at 375px (measured: 45px tall). The text scrolls to the
  referral card and rings it; it never opens inKind, so the card's disclosure is seen first. The ring stays 1.6s
  after the scroll settles (on a busy NOW list the smooth scroll alone takes ~1.5s). × fades the bar out and writes
  `hhradar-refbar-dismissed`; with storage blocked the bar just shows again next visit, with no error
  (`refBarDismissed` / `dismissRefBar` in logic.js). No referral card, no bar.
- **C3 — referral card (TJ pick C).** Tinted with `--amber-bg` and an `--amber` border in both themes (scoped to
  `#referral`, since the tip card shares `.referral`). Heading "New to inKind?", text "$25 off your first $50+
  meal. I get a credit too. Terms apply.", and a "Get $25 off" button to the referral link (new tab,
  `rel="noopener"`). Desktop keeps the QR beside it.
- **C4 —** the tip card heading is "Enjoying the radar?" (was "Like the radar?"). Text and link unchanged.
- **C5:** v1.14 in the footer and on the `logic.js` / `venues.json` cache-bust queries. `og-preview.png` not re-taken.
  README coverage numbers updated, and a "Referral bar and card" section added.

### Tests and lint
`node --test`: 164/164 (159 + 5 new: the tip heading, the dismissal key, dismiss/remember, storage throwing or
missing, and the bar/card markup). Three tests that measure the real data were re-pinned to the new file:
`dayCoverageCounts` (SUN 40/43/76/0, TUE 67/16/76/0), `dealPriceLabel` (440 priced, 360 shown) and the outside-hours
lint list. `node validate.js venues.json`: OK, 159 venues, 149 windows, 31 lint warnings (was 29). Outside-hours
and closed-day lines: gone are JBJ's Sunday special and The Southern; Present Tense moves from SUN to THU; new are
Acme Feed & Seed (MON, low-confidence hours), LinQ (FRI), NoWhere Special (FRI 4pm, Google opens 5pm) and The Side
Piece (WED).

## 2026-10-23 — BLOCK-hh-radar-fix13-20261023: v1.13 (Venmo tip link + grid polish)

TJ, 2026-10-23, verbatim:

> ~19:29 CDT: "what's next on the schedule including donation options including venmo ."

> ~19:32: TJ agreed to use his own Venmo account for tips.

> ~19:35: a screenshot of his Venmo "Venmo me" screen: "Tj White", "@Tjwhite-".

The grid items (C2–C4) are the fix12 report's items 3, 4 and its empty-state note, proposed to TJ at ~19:33;
he added nothing else.

### Data
Unchanged. `venues.json` is the v1.12 file byte for byte (159 venues, 138 windows).

### Changes
- **C1 — Venmo tip.** `TIP_URL = 'https://venmo.com/u/Tjwhite-'` (the trailing hyphen is part of the username;
  the page uses the `/u/` profile url, not the `venmo.com/code?user_id=` url TJ's in-app QR encodes). A card
  between the referral and Feedback, in the referral's style: "Like the radar?" / "Tip on Venmo: @Tjwhite-",
  the handle linking to `TIP_URL` in a new tab with `rel="noopener"`. It is built by `tipSectionHtml` in
  logic.js (so it is testable) and replaces v1.10's "Support this project ↗" footer line. On desktop (platform
  `other`) `venmo-qr.svg` sits beside it at 120px, alt "QR code for TJ's Venmo". A phone gets the link only and
  never fetches the QR (measured: no `venmo-qr` resource entry at 375px). `TIP_URL = ''` still renders nothing
  (now tested). **QR check:** made at build time with segno 1.6.6 (QR version 3, error level Q, 29 modules + a
  4-module white quiet zone, the same 37-unit SVG shape as `inkind-referral-qr.svg`); not shipped, no runtime
  library. Chromium's `BarcodeDetector` on the committed file reads exactly `https://venmo.com/u/Tjwhite-`
  (and the referral QR still reads `https://app.inkind.com/refer/XRI8MWHF`).
- **C2 — `isAllDay`.** The "starts before 14:00" rule is gone; a `special` is all-day only when a resolved span on
  a day it runs is 5 hours or more. Windows whose classification changed (all-day -> normal block), out of 46
  specials:
  - The Loading Dock, Mon–Fri 7–9am (now a full hatched block, and it can be "starting soon").
  - JBJ's Nashville, Sat–Sun 10am–2pm.
  Every other special that starts before 2pm runs 5 hours or more and stays all-day (Two Hands' 8am specials,
  Acme, Cajun Steamer, 312 Pizza, 51 North and the rest).
- **C3 — Day Grid axis.** `gridAxisStart` is fed by the new `gridBlockStarts`: only windows drawn as normal blocks
  (not all-day bars, not temp-closed rows). With all zones shown: **Mon 7am, Tue 7am, Wed 7am, Thu 7am, Fri 7am
  (The Loading Dock), Sat 9am, Sun 9am (Playdate's 9am–close happy hour, Fri–Sun).** Two Hands' all-day 8am
  specials no longer pull the weekend back to 8am. Sunday is 9am, not the 10am JBJ's 10–2 special would give,
  because Playdate starts earlier.
- **C4 — NOW empty state.** `nextStartAcrossVenues` skips an occurrence whose start date is inside the venue's
  `temp_closed` range (`nextStart`'s new `skipTempClosed`). Mon Oct 26 at 10pm, Punk Wok's next start is now
  Thu Oct 29 11am, not its closed Wed Oct 28 11am.
- **C5:** v1.13 in the footer and on the `logic.js` / `venues.json` cache-bust queries. `og-preview.png` was **not**
  re-taken: a fresh capture at `?now=2026-10-27T17:30` (the v1.12 framing) matches the committed image with no
  pixel more than 32 levels apart (2,269 of 752,400 pixels differ faintly, anti-aliasing), Live now 55,
  All-day specials 11. Neither changed window runs on Tuesday at 5:30pm.

### Tests and lint
`node --test`: 159/159 (152 + 7 new: isAllDay on the real data, gridBlockStarts, the Punk Wok empty state, the
undated-clock guard, tipSectionHtml empty, tipSectionHtml per platform, TIP_URL + venmo-qr.svg in the repo).
The one test that pinned the old 14:00 rule now pins its removal. `node validate.js venues.json`: OK, 159
venues, 138 windows, 29 lint warnings (unchanged).

## 2026-10-23 — BLOCK-hh-radar-fix12-20261023: v1.12 (cleaner deal lines, outside-hours flag, morning deals, closures, lunch text)

TJ, 2026-10-23, verbatim:

> ~18:45 CDT, with a Google screenshot of 615chuTNey marked "Permanently closed" and a NOW-view screenshot of Dog Haus:
> "the formatting seems redundant and doesn't look great. - also I think that the Punk Wok is closing next month."

> ~18:55: "Flag deals outside hours,Show morning deals"

> ~19:07, with a screenshot of Jashan's expanded lunch card and Punk Wok's grid row: "The lunch options on some of these
> aren't clear."

### Findings (the thinking thread's)
- **Redundant price.** 415 of 484 deals carried a `price`; in 76 every number in `price` was already in `desc`
  ("$2 off draft beer & wine" + "-$2"), and "-$2" printed as "— -$2".
- **615chuTNey is permanently closed** (Google, TJ's screenshot; OpenTable on research day; r/nashville "615Chutney
  Closed?"). Still on inKind's map; dropped from the radar.
- **Punk Wok is staying open; the Oct 25 closure was reversed on Oct 23.** It announced on Oct 20 it would close for
  good on Oct 25; on Oct 23 the owner said it stays open after a deal with the landlord, takes "a short break after
  the weekend" and reopens Thu Oct 29 (WSMV, 2026-10-23 3:50 PM CDT; Nashville Scene). So it is not closing next
  month: it is closed Mon Oct 26 to Wed Oct 28.

### Data
`venues.json` is `refresh-20261023/venues-20261023f.json` byte for byte (md5 `60f049abdd60aa727e119d58a4355a33`,
159 venues, 138 windows). Made from the fix11 file by `post_20261023e.py` (615chuTNey removed; Punk Wok gains
`temp_closed: [{from: "2026-10-26", to: "2026-10-28", note, source}]` and a notes sentence; `coverage` updated),
then `post_20261023f.py` (the 4 lunch windows, Jashan, Ocean Prime, Punk Wok and Single Tree BBQ, get short
reader-facing deal text and `notes`; their old research wording moves to a new optional window field
`research_notes`; Single Tree's unexplained "$10 lunch" deal becomes a note). Measured diff against v1.11: exactly
that, nothing else. Both scripts and both files are in `data-src/refresh-20261023/`.

### Changes
- **C1:** the data above; `venues.json?v=1.12`, `logic.js?v=1.12`. The validator type-checks the new optional
  `temp_closed` (array of `{from, to}` "YYYY-MM-DD", `from <= to`, `note` string, `source` URL) and window
  `research_notes` (string). Schema stays 2. README Schema/Semantics updated.
- **C2 — deal lines.** New pure `dealPriceLabel(deal)` in logic.js: null when every number in `price` appears in
  `desc` (compared by value, so "$11.00" matches "$11"), or when a price with no number ("half price", "2-for-1",
  "free") appears in `desc` ignoring case and spacing; otherwise the price, with a leading minus read as "off"
  ("-$2" -> "$2 off"). The price renders as its own muted token after the text, no dash: "Smashburger  $7". No dash
  separators in deal lines at all. The Surprise card uses the same rule. **Counts: 413 deals carry a price; before,
  413 showed one; after, 334 do (79 dropped as repeats).** No surviving price starts with a minus, so the "off"
  rewrite fires on none of today's data (every "-$N" deal already said "$N off" in its text).
- **C3 — temporary closures.** `hoursStatus` returns `temp-closed` (with `until`, the day after `to`, and the note)
  when today's America/Chicago date is inside a range; the card reads "Closed until Thu, Oct 29 · Short break;
  reopens Thu Oct 29". The venue's windows on those dates are not live, not starting soon, not on the map's live
  dots and not in either Surprise me pool; its Day Grid row for such a date (a grid weekday = its next date) shows a
  plain "Closed (temporary)" label instead of bands and blocks. Past ranges are ignored. Tests: Punk Wok at
  `?now=2026-10-28T12:00` closed, `2026-10-29T12:00` and `2026-10-25T12:00` normal.
- **C4 — deals outside posted hours.** New pure `outsideHoursDays(venue, win)` uses the same merged open stretches as
  `hoursStatus`/`openBands`: a window interval on a day the venue IS open that is partly or wholly outside them gets
  one "Outside posted hours" badge per card (NOW and grid inline card; the tooltip names the days). Never hidden. The
  whole-day case keeps "Hours conflict". validate.js lints it (WARN). Flagged, exactly the 8 the fix11 report named
  (10 windows):
  ```
  ! 51 North Taproom: happy_hour window 11:00–23:00 outside posted hours on MON
  ! 51 North Taproom: special window 11:00–23:00 outside posted hours on WED
  ! 51 North Taproom: special window 11:00–23:00 outside posted hours on THU
  ! Brugada Kitchen & Bar: happy_hour window 16:00–18:00 outside posted hours on TUE/WED/THU
  ! JBJ's Nashville: special window 10:00–14:00 outside posted hours on SUN
  ! Present Tense: happy_hour window 16:00–17:30 outside posted hours on SUN
  ! The Detroit Cowboy: happy_hour window 15:00–close outside posted hours on MON/TUE/WED/THU/FRI/SAT
  ! The Southern Steak & Oyster: happy_hour window 15:00–17:00 outside posted hours on MON/TUE/WED/THU/FRI/SAT/SUN
  ! Verna Café & Bar: happy_hour window 15:00–18:00 outside posted hours on MON/THU/FRI/SAT/SUN
  ! ZuZu: happy_hour window 16:00–18:00 outside posted hours on TUE/WED/THU/FRI
  ```
- **C5 — morning deals on the Day Grid.** New pure `gridAxisStart(starts)`: 11am, unless a shown row has a window
  starting earlier on the selected day; then that hour, rounded down, never before 6am. Header ticks, hour lines,
  bands, blocks and the now line follow the axis. On a phone the header labels every 3rd hour once the axis runs
  past 15 hours (every 2nd before), so labels never touch. Rows on a temporarily closed date do not move the axis.
  With today's data the axis starts at 7am Mon–Fri (The Loading Dock's 7–9am "Grumpy Hour") and 8am Sat/Sun (Two
  Hands' 8am specials, every day), unless a zone filter hides those venues.
- **C6:** `og-preview.png` re-taken at the fix11 minute and framing (`?now=2026-10-27T17:30`, 1440x752 CSS at DPR
  0.833 = 1200x627): 51 North's card now reads "$2 off draft beer, house wine & well liquor" with no "— -$2". Same
  URL and tags.
- **C8 — lunch and window text a stranger can read.** A lunch card says what it is in one line under the name
  ("Lunch special · Mon–Sat 11am–2:30pm · dine-in only", area only when set), and its expanded card drops the now
  duplicate schedule line. New pure `formatDays(days)`: "Mon–Sat", "Mon, Wed–Fri", "Daily", pairs stay pairs ("Sat,
  Sun"); it replaces every "Mon/Tue/Wed/..." string. A window with `research_notes` shows its `notes` as a quiet
  plain line, no ⚠; every other window's `notes`, which is research prose, moves off the card into a closed "Source
  notes" disclosure in the expanded card, no ⚠. The venue's `disagreements` (also research prose, and the other half
  of the old ⚠ block) go into the same disclosure. Confidence badges unchanged. A deal with no price shows no price
  token (Punk Wok's bento).
- **C7:** v1.12 in the footer.

### Tests and lint
`node --test`: 152/152 (139 + 13 new: dealPriceLabel x4 including the measured 413/334 counts, formatDays,
temp closures x4 including the validator, outsideHoursDays x3 including the measured lint list, gridAxisStart).
Two measured tests moved with the data: the map exemption is now the two Bellevue venues (615chuTNey was the
third), and SUN onDay 39 -> 38, TUE otherDays 14 -> 13. `node validate.js venues.json`: OK, 159 venues, 138
windows, 29 lint warnings (16 deal-text, 3 closed-day, 10 outside-hours).

## 2026-10-23 — BLOCK-hh-radar-fix11-20261023: v1.11 (hours corrected for 21 venues + open hours on the Day Grid + closed-day lint)

TJ, 2026-10-23, verbatim:

> ~18:05 CDT, his picks: "Hours fix only (Recommended),Closed-day lint,Better LinkedIn preview,LinQ to Downtown/SoBro,
> I see that MrJ's has issues - is that in the fix?"

> ~18:09: "before I paste that Mr J's has two locations with different hours. make sure those are accounted for."

> ~18:11, with a Day Grid screenshot: "ok - i want to make sure thats taken into account for other places. - i think it
> would also be helpful to have a visual on the day grid when they open in close as well."

### The data fixes (the thinking thread's; hours only, no deal changed)
`venues.json` is `refresh-20261023/venues-20261023d.json` byte for byte (md5
`db7da350d475c62d2f57d79efd98b1a0`, 160 venues). Against v1.10 it differs in exactly **21
venues**, in `hours`/`hours_source`/`hours_confidence`/`hours_notes` and LinQ's
hood/neighborhood/zone only; every venue's `windows` is unchanged. The scripts, reports and
intermediate files are in `data-src/refresh-20261023/` (`merge_20261023b.py`,
`merge-report-20261023b.json`, `venues-20261023b.json`, `post_20261023c.py`,
`venues-20261023c.json`, `post_20261023d.py`, `venues-20261023d.json`).

1. **Half-week hours** (the v1.10 report's item 3). One research helper kept only the FRI/SAT
   half of "Sun-Thu ...; Fri-Sat ..." for 8 venues. `merge_20261023b.py` fills Sun-Thu from the
   helper's own source quote for **Chauhan Ale & Masala House, Two Hands - Nashville, Nicky's
   Coal Fired Pizza, Slim & Husky's - Nashville/Buchanan Arts District, Mr. J's Original -
   Nashville**; and reverts **Philippe Chow - Nashville, Van Leeuwen Ice Cream - Edgehill
   Village, Prince St. Pizza - Nashville** to inKind's 2026-09-05 hours (low).
2. **LinQ Social Kitchen** (ik-19732) relabelled Downtown/SoBro, zone downtown
   (`post_20261023c.py`). Label only.
3. **Chain-location audit** (`post_20261023d.py`, TJ 18:11). Every multi-location brand and
   every helper note saying hours were carried over was checked:
   - 11 venues whose hours ARE inKind's 2026-09-05 values but were labelled "researched" are
     relabelled to the inKind source, confidence low: **Flour Your Dreams Bakery & Cafe,
     Salvo's Pizza - Mt. Juliet, Salvo's Pizza - Franklin, Salvo's Pizza - Smyrna, Sushi By
     Bou - Nashville, Bakersfield - Nashville, Gregorys Coffee - Opry Mills, Just Love Coffee -
     Murfreesboro East, Blue Coast Burrito - Hendersonville, Vintage Vine 100, Tantisimo**.
     (All 11 were already `hours_confidence: "low"`; only `hours_source` changes.)
   - **The Pancake Pantry - Nashville** (220 Molloy St) had been given the Hillsboro Village
     location's 6am-3pm; reverted to its own inKind hours (6am-2pm), low (was high).
   - Both Mr. J's locations carry their own hours, checked again against mrjsoriginal.com at
     ~18:10 (Nashville Sun-Thu 9-8, Fri-Sat 9-8:30; Franklin Mon-Thu 7:30-8:30, Fri-Sat
     7:30-9, Sun 7:30-8). Mr. J's Franklin's "Dinner Specials" items come from the Nashville
     page (Franklin's would not load) and stay at low confidence: no change.

Hours sources now: 126 researched, 26 inKind 2026-09-05 (unconfirmed), 8 none found.

### Changes
- **C1:** the data above; `venues.json?v=1.11`, `logic.js?v=1.11`.
- **C2:** LinQ's map-seam exception (tests) now names its new hood: Downtown/SoBro by hood,
  still East of the drawn river, so it is still outside its own (now Downtown) polygon and
  the "exception still true" test still holds. No polygon redraw.
- **C3 — open hours on the Day Grid.** Every grid row draws the venue's open ranges for the
  selected day as a quiet grey band behind its deal blocks, full row height: when it opens,
  when it closes, and the gap when it closes between lunch and dinner (two bands). New pure
  `openBands(venue, day, axisStart, axisEnd)` in logic.js shares one merge
  (`mergedRangesAround`) with `hoursStatus`, so the card line and the band cannot disagree. A
  range past midnight runs to its real close; bands clip to the 11am-2am axis (a place open
  since 7:30am starts flush at the left edge). The band is neutral ink at low alpha
  (`--hours-band*` tokens, both themes), a colour no block uses; `hours_confidence: "low"`
  bands are fainter with a dashed top/bottom edge; no hours on file = no band. Deal blocks
  are unchanged and on top. A one-line legend sits under the grid footer counts: "Grey band:
  when the venue is open · Dashed: hours not confirmed".
- **C4 — closed-day lint** in `validate.js` (WARN, non-failing; fails under `--strict`): "<venue>:
  <kind> window on <D> but hours say closed" for every window day the venue's hours leave
  out (venues with no hours on file are skipped), plus "hours on file for only <days> but a
  window on <days> (hours may be incomplete)" when the hours cover 2 or fewer days. On the
  corrected data it prints exactly three, where the sources disagree:
  - Fortuna Italian Steakhouse: happy_hour window on MON but hours say closed
  - The Side Piece Nashville: happy_hour window on TUE but hours say closed
  - ZuZu: happy_hour window on MON but hours say closed

  (Run on the v1.10 file it flags 6 of the 8 half-week venues and their "may be incomplete"
  line; Van Leeuwen and Prince St. have no window on a missing day.)
- **C5 — og-preview.png re-taken** (1200x627, 114,273 bytes, light theme, NOW view, no
  `?pos`, localStorage cleared) at **`?now=2026-10-27T17:30`** (Tue): "LIVE NOW (55)", the map
  with live counts, 51 North Taproom and Bag Lady's Fry Joint in full, and the top of a third
  card. Captured at a 1440x752 CSS viewport scaled to 1200x627: no minute from 16:00 to 17:30
  on any weekday fits more than one card at v1.10's 960px framing (JINYA's 15-deal card leads
  16:00-16:59, 360 Bistro's 17:00-17:29). Same meta tags and URL.
- **C6:** v1.11. 10 new tests (139 total): `openBands` (split day, clip, past midnight,
  back-to-back merge, closed/no hours, real Mr. J's Nashville FRI, real Chauhan agreeing with
  `hoursStatus`) and the closed-day lint (incl. the shipped data's three).

## 2026-10-23 — BLOCK-hh-radar-fix10-20261023: v1.10 (refreshed data + venue hours + lunch + referral, ready for a public post)

TJ, 2026-10-23, verbatim:

> ~17:15 CDT: "I also want to add hours open / close - if they are closed for lunch for each
> venue . - and if they have a lunch  special - I also want to add an inkind referal link / qr
> code and a buy me a coffee link"

> On the tip link: "leave a slot for buy me a coffee , I haven't signed up yet"

> On the refresh: "Re-verify all 69 HH venues (Recommended)"

> ~17:32 CDT: "Waze to radar seems to be working"

> ~17:42 CDT: "fix10 picks: 1. A: screenshot preview; 2. A: Built by TJ White + LinkedIn +
> GitHub; 3. A: referral with disclosure; 4. B: no note"

Why now: TJ plans to post the radar on LinkedIn on Mon 2026-10-26 or Tue 2026-10-27, so
strangers will open it.

### v1.9 open question: CLOSED
The v1.9 entry left one thing for TJ to confirm on a real phone: the app actually coming
forward and "back" returning to the radar. TJ, ~17:32 CDT on his Android: "Waze to radar
seems to be working." Confirmed; nothing left open from v1.9.

### inKind's map API changed (measured by the thinking thread, 17:17 CDT)
One same-origin `GET /api/v5/map` from a real app.inkind.com tab: HTTP 200, **10,975**
locations, **191** in TN. The rows no longer carry `operating_hours`, `happy_hour`, `lunch` or
any meal flag (absent from all 10,975 rows), and `zip` moved to `location.zip_code`. inKind
is now the **roster source only**; hours and deals come from research.

### Roster diff (metro cities + Nolensville): 160 venues
- **27 new:** Tiff's Treats - Nashville Bellevue, Tiff's Treats - Nashville Franklin, Tiff's Treats - Nashville Gulch, Tiff's Treats - Nashville Mt. Juliet, Tiff's Treats - Nashville Murfreesboro, Tiff's Treats - Nashville Nolensville, Single Tree BBQ, Fishmonger - Neuhoff, Fishmonger - Wedgewood-Houston, Chateau West, Jimmy Buffett's Margaritaville - Nashville, Music Row Bar & Grill, Pearl Diver, The Loading Dock, Jar 10, NoWhere Special, ZuZu, Kane Brown's, The Grilled Cheeserie, The Grilled Cheeserie - Café Cheeserie, Pins Mechanical Co. - Nashville, Anatolia Turkish, Bungalow 10 Dining, Jashan, LinQ Social Kitchen, Noir Kitchen & Cocktails, Sindoore.
- **3 gone:** Boqueria - Nashville, SunLife Organics - 12 South, SunLife Organics - The Gulch.
- Every other id, name and address is identical.

### The refreshed data (C1)
All 160 venues were re-researched by four helpers under `data-src/refresh-20261023/BRIEF-v2.md`
and merged by the thinking thread (`merge_20261023.py`; new venues' hoods from
`hood_new_20261023.js`). `venues.json` is that file byte-for-byte (md5
`79052ad64fe7cd917ae3056df95fdad8`). **139 windows** (88 happy_hour, 46 special, 5 lunch);
**61** venues with a happy hour, **76** verified no HH; windows stale on 2026-11-05: 44 (was
all 115). Hours researched for 141 venues; 11 keep inKind's 2026-09-05 hours
(`hours_confidence: "low"`); 8 have none. The block put "HH not yet checked" at 5; measured
against the file it is **10** venues with `windows: []` + `verified_no_hh: false` (plus 13
special/lunch-only venues that are not marked verified either). The provenance is in
`data-src/refresh-20261023/`, unedited.

### Changes
- **C1 — schema 2.** `validateVenues` changed in exactly three rules: `schema_version` must
  be 2; `verified_no_hh: true` is an error only next to a `happy_hour` window (`windows: []`
  + `false` = "happy hour not checked yet"; a lunch- or special-only venue can be verified
  no-HH); `kind` may be `"lunch"`. The new optional fields `hours_confidence`
  (high|med|low), `hours_notes` (string) and `lunch_checked` (boolean) are type-checked when
  present. README "Schema" and "Semantics" document it.
- **C2 — hours on every card.** New pure `hoursStatus(venue, now)` and `weekHours(venue)` in
  logic.js. Every NOW card and grid inline card carries one line: "Open · closes 9pm",
  "Closed 2:30–5pm · reopens 5pm", "Opens 5pm", "Closed today", "Closed for the day" or "No
  hours on file". Past-midnight closes end on D+1 (yesterday's late range counts as open);
  touching ranges are one stretch. The expanded card shows the week (split days as two
  ranges) and "Hours from <site> · <date>", plus "unconfirmed" when `hours_confidence` is
  low (`hoursSourceInfo`). The "Hours conflict" badge is untouched; nothing is hidden.
- **C3 — `kind: "lunch"`.** Handled exactly like `special` everywhere `special` is (NOW lists,
  counts, food-first muting, grid rows and time-sort rank), except: the tag reads "Lunch",
  the grid block is dotted green with a dashed border (both themes, `--lunch*` tokens), and
  it is never all-day. Like specials, lunch is not in the Surprise me pools. The Day Grid
  footer's "have no happy hour at all" now counts only verified venues;
  `dayCoverageCounts` gains `unchecked` / `uncheckedList`, shown as "N not checked yet",
  each listed as "Happy hour not confirmed yet".
- **C4 — referral (TJ pick 3A).** A "New to inKind?" section above Feedback: "$25 off your
  first $50+ meal with my referral link. I get a credit too. Terms apply." linking
  `https://app.inkind.com/refer/XRI8MWHF` (new tab, `rel="noopener"`). Offer wording from
  TJ's inKind app referral screen, 2026-10-23. `inkind-referral-qr.svg` is committed with
  its C2PA `<metadata>` block and `xmlns:c2pa` stripped (all 432 rects unchanged) and shown
  at 120px beside the text on desktop only; a phone gets the link only, and the image is
  not in the DOM or fetched there. **Re-decoded in this session** (Chromium's
  `BarcodeDetector` on the committed file): it reads exactly
  `https://app.inkind.com/refer/XRI8MWHF`.
- **C5 — tip slot.** `TIP_URL = ''` in index.html. Empty = nothing renders. Set = "Support
  this project ↗" in the footer. No platform is named. README "Tip link" says where.
- **C6 — credit line (TJ pick 2A).** Footer, last line: "Built by TJ White · LinkedIn ·
  Source on GitHub" (LinkedIn and GitHub are new-tab `noopener` links; the name is plain).
- **C7 — link preview (TJ pick 1A).** Open Graph + `twitter:card summary_large_image` tags,
  with no venue count in any of them. `og-preview.png` is 1200x627, 138 KB: a real headless
  Chrome capture of the NOW view, light theme, `?now=2026-10-27T16:45`, no `?pos`, with
  localStorage cleared first, taken at a 960x502 CSS viewport and 1.25 device-pixel ratio
  so the text stays legible at LinkedIn's size. `?now` shows no debug line (only `?pos`
  does). Geolocation was left unanswered for the capture, so neither a position nor a
  "Location off" line appears.
- **C8 — refresh runbook** rewritten from what actually worked on 2026-10-23, with
  `data-src/refresh-20261023/` as the worked example. Cadence monthly, next due ~2026-11-23,
  still by hand.
- **C9 — v1.10.** `APP_VERSION`, `logic.js?v=1.10` and `venues.json?v=1.10` (the venues
  query had been left at `?v=1.7` since v1.7; it changes now because the data did).

### Data-coupled tests the new roster moved (no venue data edited)
- **LinQ Social Kitchen** (new) got hood Wedgewood-Houston from `nearestNeighborhood`, but
  its point sits east of the drawn Cumberland seam, inside the East polygon. Kept as a
  single named exception in the map containment tests (`MAP_SEAM_EXCEPTIONS`), with a test
  that fails once it is no longer needed; its dot renders on the East side of the line.
- **Bellevue venues off the map edge: 2 → 3** (Tiff's Treats - Nashville Bellevue is new).
- **Day coverage, measured:** SUN 39 on the day / 40 other days / 71 none / 10 not checked;
  TUE 65 / 14 / 71 / 10.

### Data notes for the thinking thread (reported, not edited)
- **Chauhan Ale & Masala House** has hours for FRI and SAT only, but its happy hour runs
  Mon–Thu + Sun 16:30–17:30, so every one of its happy-hour cards shows "Closed today" plus
  "Hours conflict". Its notes say the time is "listed under Sun-Thu hours"; those
  Sun–Thu hours look like they were dropped in the merge.
- The block's own example, "Closed 2:30-5pm" at Chauhan 15:00, is Jashan's gap (14:30–17:00);
  Chauhan's Friday gap is 14:00–16:30.

### Tests
`node --test`: **129 / 129** (107 old, of which 4 data-coupled ones were updated as above,
+ 22 new: the v2 validator rules including "not checked yet", lunch kind, `hoursStatus`
incl. a split day, past-midnight closes, the week wrap and minute boundaries, `weekHours`,
`hoursSourceInfo`, the coverage split). `node validate.js venues.json`: OK (160 venues, 139
windows; 16 lint warnings, which do not fail).

## 2026-09-11 — BLOCK-hh-radar-fix9-20260911: v1.9 (open the nav app directly, never via its web page)

TJ, 2026-09-11 ~05:05 CDT, verbatim:

> "it navigates to the waze web page before opening up the app so when I try to go back it
> closes the page completely and I have to reopen from the link."

And ~05:10 CDT, verbatim:

> "i have an android, but this should work on either."

**Correction of record: TJ's phone is Android (Chrome), not an iPhone.** Every earlier block
that said "TJ's iPhone" was an author's assumption TJ never made. Both platforms are handled
here; Android is the one that was actually measured.

### The bug
v1.8's Directions control was an `<a target="_blank">` pointing at an HTTPS universal/app
link (`https://waze.com/ul?...`). A universal link is a **web page first and a hand-off
second**. Chrome opens a new tab (a Custom Tab from the home-screen shell), loads waze.com,
and only then switches to the app — so the tab TJ backs out of has one entry of history,
closes, and takes the radar with it. iOS Safari does the same thing. The vehicle was the
problem, not the destination.

### The fix (C1)
- **`navUrl(app, venue, platform)` now returns `{app, web, builtinFallback}`** instead of one
  string, and the platform is detected once from the UA (`detectPlatform` → `android` | `ios`
  | `other`).
- **Android — Chrome `intent://` urls**, which open the app if it is installed and otherwise
  go straight to the fallback, with no intermediate page and no orphan tab:
  `intent://?ll=…&navigate=yes#Intent;scheme=waze;package=com.waze;S.browser_fallback_url=…;end`
  for Waze, the equivalent against `com.google.android.apps.maps` for Google Maps, and
  `geo:lat,lon?q=lat,lon(Name)` for "Default maps app", which hands Android's own chooser the
  point.
- **iOS — bare schemes** from the same page: `waze://`, `maps://`, `comgooglemaps://`.
- **Launched with `location.assign()` from the tap handler, not a link.** An intent that
  resolves brings the app forward *without unloading the page*: the radar is still there,
  same scroll, same open card, when the reader comes back.
- **The Directions control is a `<button>` on phones** — no `href`, no `target`. The `target`
  was the orphan tab. Desktop keeps an `<a target="_blank">`, because there is no app to
  launch there.
- **An honest fallback where the platform gives none.** `intent://` carries its own
  `S.browser_fallback_url`; `geo:` and the iOS schemes do not — they fail *silently*. Those
  arm a 1.2s timer and, if the page is still visible (i.e. nothing came forward), insert a
  "Didn't open? Open in browser ↗" line to the https url. Cleared on `visibilitychange` and
  `pagehide`.
- **Per-platform chooser**: Android `Waze · Google Maps · Default maps app`, iOS
  `Waze · Apple Maps · Google Maps`, desktop `Apple Maps · Google Maps · Waze web`. The note
  gains "Opens the app directly. If it isn't installed you'll get a browser link instead."
  The Settings pills follow the same per-platform list. A preference saved under v1.8
  (`waze` in TJ's case) stays valid on every platform.

### One thing the block missed, found by reading the code it was changing
The block specified the Directions control only. But the **chooser's own buttons had exactly
the same bug**: they were `<a target="_blank">` to the HTTPS link, with the comment "this
anchor IS the navigation". So the *first* tap — the one that answers "which app?" — would
still have gone through waze.com and still stranded the reader in an orphan tab. Fixing the
Directions control alone would have left the bug live for every new reader and for TJ
himself the moment he changed apps in Settings. The chooser picks are now buttons on phones
too, and answering the question launches the app directly (`openNav` on the answering tap).

### Two smaller corrections to the block
- The block puts the fallback timer on **iOS only**. But Android's `geo:` — which the block
  itself introduces as "Default maps app" — has **no** `S.browser_fallback_url` and fails
  silently, so an Android reader on that option would get a dead button. The timer is keyed
  off `builtinFallback`, not off the platform.
- The block's `/iphone|ipad|ipod/i` detection misses **iPadOS 13+**, which reports a desktop
  "Macintosh" UA by default. Such an iPad is classified `other` and gets the desktop `<a>` —
  which still works (maps.apple.com hands off), just without the direct launch. Left as the
  block specified rather than sniffing touch points; noted rather than silently "fixed".

### Verified
- `node --test` — **107/107 passing** (95 before; 12 new covering `detectPlatform`, exact
  intent/scheme strings per platform, the encoded `S.browser_fallback_url` round-tripping back
  to the web url, `navApps()` per platform, the phone control carrying no `target` and no
  `href`, the desktop control still being an `<a>`, and the fallback timer showing the line
  when the page stays visible and not when cancelled first — fake timers, no DOM).
- `node validate.js` — OK, 136 venues / 115 windows, 0 errors (2 pre-existing lint warnings,
  unchanged).
- **Measured in Android Chrome emulation** (Pixel 8 UA, 375x812): platform detected
  `android`; all **51** Directions controls render as `<button>`, **0** carry `target`, **0**
  carry `href`. A tap with Waze saved calls `navUrl('waze', venue, 'android')` →
  `intent://?ll=36.161037,-86.779103&navigate=yes#Intent;scheme=waze;package=com.waze;S.browser_fallback_url=https%3A%2F%2Fwaze.com%2Ful%3Fll%3D36.161037%2C-86.779103%26navigate%3Dyes;end`
  and then `location.assign()` — **no new tab, no waze.com page, page never left the radar**.
  The answering tap on the chooser both stores `waze` and launches. Desktop UA still renders
  `<a target="_blank" href="https://waze.com/ul?...">`. No console errors.
- **What could not be measured here:** emulation cannot install Waze, so the app actually
  coming forward — and the "back" behaviour that is the whole point — is for TJ to confirm on
  the phone. The Browser pane also reports `visibilityState: 'hidden'` at all times, so the
  fallback line's screenshot was taken with that one value stubbed to `'visible'` (what a real
  phone reports when nothing opened); the code path is otherwise untouched.

## 2026-09-11 — BLOCK-hh-radar-fix8-20260911: v1.8 ("will I make it?" + tap-to-navigate)

TJ, 2026-09-11 ~04:35 CDT, verbatim:

> "if there is a way to know the location it could estimate the time it would take to get
> there - basically to know will I miss it or do I still have time - also a way to click on
> the address to bring up a maps app on the phone easily."

And ~04:38 CDT, verbatim:

> "I use waze on my phone no google maps"

Both answered on the phone, with the scope guard intact: **no backend, no routing API, no
runtime libraries.** The reader's position never leaves the device — the estimate is computed
locally from a straight-line distance and says so, and the address link hands the reader to a
maps app that knows the traffic.

- **A verdict line on every NOW card, once a position is known (C2).**
  "≈ 11 min drive · you'd make it (ends 6pm)" / "cuts it close" / "you'd miss it" / on a
  starting-soon card, "≈ 16 min drive · you'd arrive 4:46pm, starts 5pm". `make` means at
  least 20 minutes on the ground; `close` is any arrival before the end; `miss` is arriving
  at or after it. No position, no line — and one note at the top of NOW instead of noise on
  54 cards.
- **`miss` cards are dimmed, not removed, and sort to the bottom of Live now.** The venue is
  still a real happy hour and the reader may know a faster road than the app does.
- **A Drive | Walk toggle beside Food/Drink**, persisted in `hhradar-travel`.
- **The address is a link into the phone's maps app (C1).** Present on every card in every
  view — NOW, the Day Grid's inline card, and the Surprise card — at a 44px touch target,
  with `event.stopPropagation()` so tapping it never also toggles the card open.
- **Which maps app is asked once, not guessed.** The first tap on a Directions link opens a
  three-way chooser (Waze · Apple Maps · Google Maps); the answer is stored in
  `hhradar-navapp` and every address link on the page is rewritten to it. It is changeable
  afterwards under a new **Settings** disclosure beside Feedback. Before a choice exists the
  link points at Apple Maps on Apple platforms and Google Maps elsewhere — but TJ will pick
  Waze on his first tap and never see the chooser again.
- **Surprise me will not offer a bar you cannot reach.** With a position, `miss` candidates
  are filtered out of the **Now** pool (`surprisePools(..., {reachable})`). Measured: 25
  consecutive rolls at 17:30 produced zero unreachable picks.
- **`?pos=LAT,LON` debug override** alongside `?now`, with the same contract — ignored unless
  present, never persisted, never sent — plus a red banner on screen while it is in force.

### Two things the block got wrong, both found by measuring

1. **The drive-time formula is not monotonic.** The block specifies flat speed bands keyed on
   road miles: 18 mph to 3, 24 mph to 8, 32 mph beyond. At 5.9 straight-line miles the 24 mph
   band charges 30 minutes; at 6.0 miles the 32 mph band charges **25**. Driving further
   would have shortened the estimate by five minutes. `driveEstimateMin` therefore floors each
   band at what the band below it charged at its own ceiling — the block's arithmetic is
   untouched inside a band, and the clamp only binds just past a boundary (6.0–7.9 mi all read
   30 min). A monotonicity test sweeps 0–40 miles in 0.05-mile steps.
2. **The C2 acceptance criterion cannot be met at 16:30.** The block asks for "at least one
   `make` and one `miss`" in the 16:30 NOW view with `?pos=36.15,-86.78`. Measured across all
   seven days: **16:30 yields zero `miss` cards on every one of them.** The happy hours live at
   16:30 that are far away (Franklin, Murfreesboro) run long — JoJo's Fish House in
   Murfreesboro is 31.6 mi and a 90-minute drive, but its window has 150 minutes left, so it
   is a comfortable `make`. The only short windows at that hour end at 17:00 and belong to
   downtown bars ten minutes away. The earliest hour that shows all three verdicts is
   **17:30**, on every day of the week. Both views are in the shipped evidence.

Everything else in the block landed as written.

## 2026-09-11 — BLOCK-hh-radar-fix7-20260911: v1.7 (Surprise me = Now | Later)

TJ, 2026-09-11 ~04:18 CDT, verbatim:

> "I tested the roll again feature - doesn't change anything."

And the design, ~04:25 CDT, verbatim:

> "I'm thinking surprise me could be a now or a later option. If its pushing the next live
> event that's not really a surprise."

**He was right and the spec was the bug.** v1.5's `pickSurprise` walked a tier ladder — live
now, else starting within 2h, else "tonight's earliest" — and the last tier was defined as the
ties at the *single* earliest start. Measured at the hour TJ tested (04:20, nothing live,
nothing starting for six hours) that tier held **two** candidates, the two Blue Sushi rows at
11:00, so Roll again flipped between two near-identical cards or appeared to do nothing at all.
A fallback with one candidate cannot roll. v1.5 was built exactly to spec; the spec was wrong.

- **The ladder is gone. The card has a Now | Later switch (C1).**
  - **Now** = live this minute, or starting within 2h. **Later** = a uniform draw across
    *everything else still to come in the service day* — not the next one up, which is the
    part TJ called out as "not really a surprise."
  - The switch opens on **Now** when anything is on, otherwise on **Later**, and says why:
    "nothing on right now — here's a later pick." The empty half is disabled but still
    rendered, with its count in the aria-label — a control that vanishes is how v1.5 read as
    broken in the first place.
  - **Service day = bar time, not calendar time**: it runs to 03:00 the next calendar day, so
    01:00 Saturday still belongs to Friday night. Every horizon is measured in
    minutes-from-now, which sidesteps the week-boundary wrap that `inIntervalWrapped` exists
    to paper over.
  - **Two fallbacks.** On the **Day Grid**, Later is the *selected day's* full set
    ("Sunday — 12pm–9pm") — how a friend plans Saturday from a Tuesday couch; selecting today
    is not an override and falls back to the clock. When the service day is past its last
    start, Later rolls over to **tomorrow's** full set ("tomorrow — Sat 3pm–6pm").
  - **Rollover drops venues that are open as you read the card.** Not in the block, added
    after measuring: this dataset has no happy hour starting after 18:30 except Fri/Sat, so
    *any weekday afternoon* lands on the rollover, and at 16:30 Tuesday **41 of the 53**
    tomorrow candidates were live at that moment. Offering "come back tomorrow" for a bar
    that is open right now is the same non-surprise TJ complained about wearing a different
    hat. If the drop empties the pool the unfiltered set is kept — a repeat beats a blank card.
  - **Roll again always moves**: `pickSurprise` takes `exclude` (the current pick's key) and
    draws from the pool minus that one. At a pool of exactly one the button is replaced by
    "That's the only option in this pool" — the honest version of a button that does nothing.
    `poolSize` stays the count *before* the exclusion, so "one of N candidates" keeps meaning
    what it says.
  - **Specials no longer enter either pool.** "Surprise me" promises a happy hour, and an
    all-day special is not an event. This is a small narrowing from v1.5, which let a live
    special win the top tier (7 of its 48 live candidates at 16:30 Tuesday).
  - Food-first still applies *within* whichever pool is armed, unchanged.
  - New pure logic: `surprisePools(venues, now, {day})` → `{now, later, laterLabel,
    laterScope, laterDay, serviceDay, horizonMinutes}`, plus `candidateKey`, `serviceDayOf`
    and `minutesUntilServiceEnd`. 17 tests, including the block's (a)–(f) measured against
    the real `venues.json`.

- **The card now lives in whichever view is on screen**, the Day Grid included — the day
  override is unreachable otherwise. `surpriseHtml(host)` returns '' for the inactive view and
  `showTab` drops the stale copy, so exactly one card is ever in the DOM and its controls moved
  from ids to classes.

- **The when-label is derived from the pick's own day, not the pool that produced it.** Caught
  in the browser: a Sunday pick made on the grid relabelled itself "tomorrow — Wed" after a tab
  switch, because the pools move underneath a pick that stays put.

- **Cache-bust `?v=` → 1.7** on `logic.js` and `venues.json`. index.html gained a call into
  `L.surprisePools`, so a stale cached `logic.js` beside a fresh `index.html` is the v1.2
  hard crash, not a stale-looking page.

**Measured, live, at the dead hour TJ tested** (`?now=2026-09-11T04:20`, all zones): the card
opens on Later, Now disabled, "one of 36 candidates" — six rolls, six venues, five distinct
start times: Dog Haus East Nashville (3pm), The Detroit Cowboy (4pm), Saint Anejo (2pm),
Common Ground Berry Hill (3pm), Blue Sushi McEwen (11am), Virago (5pm). Where v1.5 alternated
between two Blue Sushi rows forever.

## 2026-09-11 — BLOCK-hh-radar-fix6-20260911: v1.6 (feedback box rewritten for strangers, fix5 loose ends)

TJ, 2026-09-11, verbatim:

> "me / someone told me doesn't make sense for someone else to read - lets button this up and
> get any other fixes in that are needed."

And, ~04:14 CDT, on the wording:

> "they may want to give feedback that they liked something"

- **Feedback box, written for a stranger (C1).** The reader is now a friend of TJ's who has
  never heard of this project, so every word had to make sense cold.
  - The **"me / someone told me" toggle is gone.** It encoded the maintainer's relay case —
    friends submit directly — and with it goes the `relayed:` flag on the context line.
  - Copy: summary is **"Feedback"** (was "Feedback / ideas"); the lead line is
    "Like something? Want something? Found something broken? Tell us — no account needed.
    Notes stay on this phone until you send them." The textarea placeholder is
    "What did you like, wish for, or run into?" and the name field is
    "Your name (optional)" (was "From (optional)"). Praise, ideas and problems are invited
    equally — the v1.5 copy ("Anything odd, missing or wrong?") only asked for complaints.
  - **One obvious action.** **Send** is primary and does the whole job: anything typed is
    added as a note first, then every pending note goes. **Save for later** is the secondary
    (adds without sending). "Prefer a form? Open it" is a small text link, not a third
    button. v1.5's separate, permanently-disabled-looking **Send all** is gone — in a
    screenshot it read as broken, which is exactly what TJ saw.
  - **Optional mood chips** — 👍 Liked it · 💡 Idea · 🐛 Problem — single-select, not
    required, tapping the chosen one clears it. They prefix the note with
    `[liked]`/`[idea]`/`[problem]` so the inbox sorts itself with no Form schema change.
    They fit one 44px row at 375/390/430 (measured), so they stayed. The tagging rule is
    `composeNote()` in `logic.js` — pure, and there so the tests can reach it (3 new tests).
  - After Send: **"Sent — thank you."** with a 3-second **Undo** that cancels the clear, not
    the POST ("Put back in the list — but they were already sent, so Send would file them
    twice"). Offline: **"Kept on this phone — try again when you're online."**
  - **"What gets sent with a note"** is a real disclosure sitting directly under the buttons
    (`.fb-status:empty` collapses the row and its flex gap, so nothing floats at the bottom
    any more), and it now says it in plain words: "the app version, which screen and day you
    were on, your zone filter, the last place you tapped, and your screen size. **Never your
    location.**" The live context line is shown underneath it.
  - Textarea and name field stay at 16px (iOS zoom floor); every target in the box measures
    >= 44px.
- **Grid footer punctuation (C2).** The separator really was disappearing, but not for the
  reason the block assumed — there was no missing space in the source. Two things together:
  `details.cov-pop > summary` was `display: inline-block`, an atomic box too wide to break at
  390px, **and** Chrome wraps a `<details>`'s children in a `::details-content` **box that
  exists even when closed**. A block box inside an inline element splits the line, so the
  sentence was force-broken after "…other days" and the following space collapsed at the
  start of the new line — rendering as `other days· 67`. Fixed by making the summary
  `display: inline` (its 44px hit box now comes from 15px of vertical padding, which on an
  inline box grows the target without growing the line) and dropping `::details-content`
  when closed. The two separators also carry an NBSP before the `·` so neither can orphan.
  The footer is one flowing sentence again: 3 lines → 2 at 390px.
- **"In n zones:" prefix (C2).** Already shipped in v1.5 and rendering correctly —
  re-measured live before touching anything. No change. See the fix6 report.
- **Sheet timestamps are UTC (C2).** Code cannot change a Sheet's time zone. README now says
  so, points at the local time carried in every note's context line, and gives the manual
  fix (File → Settings → Time zone → Central → Save).
- **Header "Feedback" link (C2).** Already existed in v1.5 (`#hdr-fb`, top right) and already
  opened the box, scrolled it into view and focused the textarea. Verified, not rebuilt.
- **Mobile, measured again at 375/390/430 (C3).** Sub-44px targets: **7 → 0.** The zone-row
  "All"/"None" pills were 40px wide (no count badge to pad them), the zone-summary pill was
  42px tall so its stretched caret measured 44×42, and the footer's README link was a 48×14
  target. Footer type 11.5px → 12px. Inside the feedback box, 11/11.5px text → 12px.
  No horizontal overflow at any of the three widths (`scrollWidth` == viewport).
  **Still under 12px, deliberately, and listed rather than changed:** the grid hour ticks
  (10px), the grid row venue name (11px), the zone pill count badge (11px) and the hood-strip
  zone label (11px). Each is a measured v1.5 decision — the row label comment records that
  two 44px targets plus >= 12 characters of venue name do not fit at 375px above 11px — and
  raising them would undo that trade, which is a redesign C3 did not ask for.
- **v1.6** in the footer, `APP_VERSION`, and the `?v=` cache-bust on both `logic.js` and
  `venues.json`. Tests 64 → 67; validator unchanged at 136 venues / 115 windows.

## 2026-09-10 — BLOCK-hh-radar-fix5-20260910: v1.5 (feedback for anyone, mobile pass, "Surprise me", grid footer wording)

Two sources this round. TJ's asks are PRIMARY; the friend's are SECONDARY and rank second
wherever they conflict (nothing did).

PRIMARY — TJ, 2026-09-10, verbatim:

> "I had thought of a couple of things while I was using it, but I forgot before I got back
> here - so I think it would be helpful to have a feedback at the bottom of the page if
> that's possible that you can read."

> "I think it would be nice to be able to optimize for mobile as well- I ran into a couple of
> issues viewing my self from my phone. - also should figure out the absolute best way to
> provide feedback for me and anyone that uses it."

SECONDARY — a friend of TJ's, relayed by text 2026-09-10, verbatim (the first outside user):

> "I like the github pages haha. I like the amount of filtering and selection available. And
> the links to the official page. You could add a feature that "randomly selects" a place
> and a recommendation. Could target people that can't make decisions. There's a "xx have
> nothing available on X-day", but I wasn't able to get it to change to say that something
> was available? Might just be I'm on mobile and would get a different view in full screen"

- **Feedback box, for anyone, no account (C1).** A `<details>` at the bottom of the page
  (plus a "Feedback" link in the header) holding a textarea, a remembered `From` field, a
  me / someone-told-me toggle for relayed notes, **Add note** and **Send all**. Every
  keystroke goes to `localStorage`, so a note typed on a phone survives closing the tab;
  Add note stamps it with local time and an auto context line. Send all POSTs each pending
  note to a published Google Form's `formResponse` endpoint —
  `fetch(url, {method:'POST', mode:'no-cors', body: FormData})` — and rows land in a private
  Sheet the thinking thread reads through the Drive connector. **This is the one runtime
  call the page makes to anything but its own files, and only on the user's tap** — recorded
  in the README as a deliberate exception to "bake, don't fetch". The response is opaque
  (status 0) by design, so the confirmation says "sent (probably — the page cannot see
  Google's answer)"; a throw (offline) keeps the notes and says "kept on this phone". A
  secondary "Open the form instead" button carries the same note as a prefilled Form URL for
  the case where the POST is blocked. No GitHub anywhere in the user path.
  The context line carries: version · view (NOW or GRID + day) · zone filter · sort ·
  Food/Drink · any `?now=` · last expanded card · viewport width · standalone yes/no ·
  browser family. **Never location** — the feedback code does not read `state.geo`.
  The three `entry.*` field ids were re-read from the live viewform's `FB_PUBLIC_LOAD_DATA_`
  before being hard-coded, and matched the ids the block supplied exactly.
- **Mobile pass (C2).** Measured at 375/390/430 portrait and 844×390 landscape, before →
  after (full table in the fix5 report):
  - Sticky chrome at 390×844: **316.3px / 37.5% → 205.4px / 24.3%.** The v1.4 zone row wrapped
    to five lines on a phone (184px on its own); below 600px it is now a single
    "Zones: All · edit" line with the Map button, expanding on tap into the full pill row.
    375 → 25.3%, 430 → 22.0%.
  - Landscape 844×390: **208.3px / 53.4% → 107px / 27.4%.** The title and the tabs share one
    line, and a new `display: contents` `.controls` wrapper puts the Food/Drink row and the
    zone line side by side — two rows of chrome instead of four. `display: contents` means
    the wrapper changes nothing at any other width.
  - Tap targets < 44×44 CSS px at 390: **146 → 0** (and 0 at 375, 430 and landscape). The
    chip carets were 7.8×10; grid row links were 36×35; day tabs, sort pills, the tabs and
    the Food/Drink pills were all 30–35px tall. Grid rows are 45px on phones, not 44: the
    1px bottom border is inside the box, so a 44px row makes its full-height links 43 tall.
  - Grid row label: **9 → 15 characters** before the ellipsis at 390 (12 at 375, 19 at 430).
    Needed 55% of the row, 11px type, 6px of left padding and no inter-item gap; the binding
    case is 375, not 390. Hour ticks every 2 hours, 0 overlapping pairs at every width;
    blocks stay ≥ 6px; the now-line still renders.
  - Safe-area insets (`env(safe-area-inset-*)`) on the header, both control rows, `main`,
    the feedback wrapper and the footer, on top of the `viewport-fit=cover` v1.4 already had.
  - `100dvh` on `body` with a `100vh` fallback. Nothing in the page assumed full height
    before, so there was no iOS-100vh bug to fix — this is a guard, not a repair.
  - Every field is 16px so iOS does not zoom the page on focus; `touch-action: manipulation`
    on every control; user scaling left ON (accessibility).
  - Cache: `<meta http-equiv="Cache-Control" content="no-cache">` plus `?v=1.5` on BOTH
    `logic.js` and `venues.json`, so a home-screen launch picks up an update instead of
    re-using the shell iOS is holding. Bump both whenever `APP_VERSION` changes.
  - No horizontal scroll at 375, 390, 430 or landscape (`scrollWidth === clientWidth`, and
    zero elements outside the viewport box).
- **"Surprise me" (C3, the friend's idea).** A dice button in the NOW toolbar rolls one hero
  card: uniform random among windows LIVE NOW inside the current zone filter, with the food
  pool taking the whole draw whenever it is non-empty (drink-first mirrors it). Falls back to
  STARTING SOON, then to the single earliest start still to come — labelled "tonight's
  earliest". `pickSurprise(candidates, rng, opts)` is pure with an injected rng; nine tests
  cover food preference across the whole rng range, both fallbacks, the earliest-start
  narrowing, determinism, and rng values of 1/NaN/undefined. Measured: at
  `?now=2026-09-08T16:30`, ten rolls returned ten food deals out of 39 candidates; at
  `?now=2026-09-09T03:30` the card reads "nothing live or starting soon — tonight's earliest".
- **Grid footer wording (C4, the friend's confusion, reproduced).** "N venues have nothing on
  DAY" folded the 67 venues that have NO happy hour on any day into the same number as the
  ones that simply have theirs on another day — so on every day the number looked enormous
  and the app read as if nothing was ever on. It now reads
  "**58 venues** with happy hours on Tuesday · 11 have them other days · 67 have no happy
  hour at all", computed inside the zone filter (prefixed "In N zones:" when filtered), with
  "have them other days" opening a list of those venues and the next day each one is on. The
  three numbers partition the filtered roster — asserted for all seven days, with SUN
  (34/35/67) and TUE (58/11/67) pinned to measured values — and the footer prints a warning
  badge if its own count ever disagrees with the rows drawn.
- **Small (C5).** The Gulch map label moved from 36.1440,-86.8060 to 36.1415,-86.8075:
  clearance from the Downtown block **11.1 → 15.8 view units** by the model, 2.5 → 4.7 units
  horizontally and 9.7 → 14.4 vertically as rendered. `zoneLabelBox` had a real modelling
  bug behind that — it sized each block from the NAME line alone, but the count line is often
  wider ("Gulch" 32.2 units vs "15 today" 39.0), so the v1.4 overlap test could not see the
  crowding at all; it now takes the wider of the two, and a new test enforces ≥ 12 units of
  clearance on every pair. North of Downtown the East/Germantown seam now sits on the RIVER
  polyline vertex-for-vertex instead of ~0.0008 lon east of it (1.22 view units, ~1.3 CSS px
  at the 390 render), so the river stroke is the boundary rather than a line drawn just
  inside Germantown; `downtown` carries the moved triple point too, no venue changes zone,
  and a test pins all three polygons to the river vertices.
  Outer-suburb count badges needed no change — v1.4 already renders `hoodPillHtml` for the
  suburb rows, so those chips have shown their count whenever it is > 0 since v1.4
  (measured on the Day Grid: Smyrna 1, Murfreesboro 2, Mt. Juliet 1, Hendersonville 1).
- **localStorage helper (P5).** fix1 established the try/catch-per-call-site idiom but never
  named a helper; by v1.4 it was copied at six sites and the feedback box writes on every
  keystroke. `lsGet` / `lsSet` / `lsGetJson` now carry it, guarding reads as well as writes
  (Safari private mode throws on `getItem`, not just `setItem`), and all six old sites use them.
- Tests: 47 → 64. `node validate.js venues.json` unchanged (136 venues, 115 windows).

## 2026-09-06 — BLOCK-hh-radar-fix4-20260906: v1.4 (map redone, zone controls tidied, links on grid rows)

Per TJ's fourth-round feedback, verbatim:

> "feedback not great on the map and functionality and just general on how the additions
> look. Also the Links never landed for the restaurants so you don't need to drill into the
> item. to get it."

- **Links on every grid row (C1).** Each `.grid-rowlabel` now carries the same two targets
  the NOW card has — "ℹ︎" → `bestSourceUrl(venue, win)` and "K" → `venue.inkind_url` — as
  36px-wide, full-row-height anchors that `stopPropagation()`, so tapping one opens the link
  and never toggles the row. The venue name ellipsizes into whatever is left; the decorative
  🍸 that was repeated on every row was dropped to buy that space, and rows grew 34px → 36px
  to make the tap targets square. Below 600px the row label widens 34% → 46% so two 36px
  targets and a readable name still fit. Measured: 34 rows / 68 anchors on the SUN grid at
  1280 (`.grid-inner a` = 2 × rows), tapping a link leaves the row closed, tapping the name
  still opens it. All 136 venues have an `inkind_url` and every window resolves a source, so
  the 2-per-row ratio holds for the whole dataset, not just the sampled day.
- **Zone row is one steady line (C2).** The v1.3 bug was structural: hood sub-chips rendered
  inside the zone's own flex-column wrapper, so expanding a zone stretched that zone's pill
  and shoved its neighbours onto a second row. The hood strip is now a **sibling** of the
  zone row, never a descendant of a pill, and only one zone is expanded at a time
  (`state.expandedZone`, replacing `state.expandedZones`). Pills are `flex: 0 0 auto`; the
  row is `nowrap` at ≥900px and wraps below. All / None / Map moved into the same row at the
  right end. Measured at 1280: eight pills + All/None on one line (all tops = 142px), and
  expanding West leaves every other pill's x and width **byte-identical**. At 375: pills wrap
  to four lines with the same widths as at 1280 (no stretch) and `scrollWidth` stays 375.
- **The map, redone (C3).** `voronoiCells` no longer renders anything — it and its three
  tests stay as the geometric cross-check on the hood centroids — and the map is now six
  hand-authored `ZONE_POLYGONS`, one per core zone, over a `RIVER` polyline and three
  `INTERSTATES` hints. Zone fill 0.55 alpha selected / 0.12 deselected with a 1.5px border in
  the zone hue; labels are short names ("Germantown", not "Germantown & North" — 108px of an
  320px canvas) with a live/today count beneath, at hand-set anchors rather than centroids;
  venue dots 3px, live dots 4.5px in the warm accent with a dark halo; the user's position as
  a blue dot when granted. Tapping a polygon toggles that zone exactly like its pill.
- **Suburbs off the map (C4).** The ten solid-orange tiles are gone. Franklin & Brentwood and
  the eight outer hoods are two labelled rows of the same pill component under the map,
  hue-tinted only when selected, with the count badge dropped (and the pill dimmed) at 0.
- **One pill component (C5).** Zone pills, hood chips, day tabs, Time/Distance/Name and
  Food/Drink now share `.pill` — same radius, height (30px), font and selected treatment —
  replacing the three separate styles v1.3 had. Content column 720 → 840px at ≥1200px (with
  `.layout` raised to 1240px to match), so the grid's hour columns breathe. The duplicated
  "Location unavailable…" line above the map is gone; it renders once, at the top of the NOW
  view. Section headings are untouched (no zone-dot legend had been added).
- **v1.4 (C6).**

**Polygon vertex source.** Vertices are `[lat, lon]`, authored from the venue coordinates in
`venues.json` (see `data-src/` and the per-zone extents below) and snapped outward to the
obvious edges: the **Cumberland River** for Downtown/Germantown vs East, **I-40** for the
Gulch/Midtown vs Germantown line (lat ≈ 36.165), **I-65/I-440** for the southern edge of the
core, and **Charlotte Ave / Richland Creek** (lon ≈ -86.815) for the west divide. Measured
per-zone venue extents used to place them: downtown lat 36.1522–36.1642 / lon -86.7813–
-86.7675; gulch 36.1370–36.1638 / -86.8049–-86.7745; north 36.1660–36.2016 / -86.8084–
-86.7730; east 36.1521–36.2311 / -86.7598–-86.6947; south 36.1045–36.1429 / -86.8145–
-86.7675; west (excluding Bellevue) 36.0974–36.1625 / -86.8880–-86.8195. The six polygons
tile the extent with **zero overlap and zero gap** (sampled at 900×900: 315.14 km² covered of
a 315.13 km² extent) and the `RIVER` is drawn as the Downtown/East seam itself rather than as
a second line beside it — which puts it within ~450 m of the true channel through downtown,
close enough to orient by and one edge instead of two.

**The Downtown/Gulch seam, and why it is notched.** The hood labels in `venues.json` came
from a nearest-centroid heuristic, and along this seam they interleave: going south-west,
Legendary Wings/The Urban Perk (36.1559,-86.7736, *Downtown*), The Herban Perk & Pantry
(36.1551,-86.7745, *Gulch*), koshō (36.1539,-86.7758, *Gulch*), City Winery
(36.1522,-86.7764, *Downtown*) — D, G, G, D along one diagonal, with Legendary Wings and
Herban Perk only ~110 m apart. **No straight boundary can separate them.** The Downtown
polygon therefore carries a notch (vertices `[36.1531,-86.7778] → [36.1537,-86.7724] →
[36.1573,-86.7757]`) that the Gulch polygon mirrors vertex-for-vertex, keeping koshō and
Herban Perk in the Gulch while City Winery and Legendary Wings stay Downtown. Margins at the
tightest points are ~0.0008° (~70 m), which the containment test pins.

**Premises verified (measured).**
- **P1 — two-thirds right, and the headline number is wrong.** Live footer read
  `v1.3 · 136 venues · 115 windows` ✓ and `.grid-inner a` = **0** ✓. But the West zone chip
  measured **466px** when expanded, not 1233px — 1233px is the width of the `.hood-chips`
  *container*, not the chip. And the mechanism is stated wrong: `.hood-chips` does **not**
  render inside the chip (`document.querySelector('.chip .hood-subchips')` → null). What
  actually happens is that `.hood-subchips` renders inside `.zone-chip-wrap`, a
  `flex-direction: column` **sibling** wrapper, whose default `align-items: stretch` widens
  the chip to the wrapper. The symptom the block describes is real — the expanded West pill
  pushed "Franklin & Brentwood" and "Outer suburbs" to a second row (pill tops 177 → 242) —
  the diagnosis just names the wrong element.
- **P2 — fully confirmed.** 11 `path.cell-fill`, every one at `fill-opacity` 0.35; no
  river/road lines (0 `polyline`/`line`); 98 venue dots; 11 labels; 10 suburb tiles;
  viewBox `0 0 320.0 268.1`.
- **P3 — confirmed.** `voronoiCells` (3 tests) and `nearestNeighborhood` (1 test) were green
  on main, 38/38 passing, and are still green: 47/47 after this block's 9 new tests.
- **P4 — false as stated.** The block expected only Bellevue outside lat 36.09–36.22 /
  lon -86.90–-86.70. **Four** core venues fall outside it: the two Bellevue ones (615chuTNey
  36.0732,-86.9187; Fortuna Italian Steakhouse 36.0453,-86.9545) **and two East Nashville
  ones the block did not anticipate** — E+ROSE - East Nashville at **36.2311** (north of
  maxLat) and Gregorys Coffee - Opry Mills at **-86.6947** (east of maxLon). That makes the
  stated extent self-contradictory: C3 demands every core venue sit inside its own zone
  polygon *and* every vertex sit inside the extent, which no East polygon could satisfy. The
  extent was widened to **lat 36.09–36.24 / lon -86.90–-86.69**, which leaves exactly the two
  Bellevue venues outside — the two the block already expected to be off-map. A test
  (`MAP_EXEMPT_HOODS`) pins that exemption at exactly two so it cannot silently grow.

**Adaptations and things the block got wrong, called out rather than silently fixed.**
- **The viewBox is 320×283, not "~320×260".** That is just the arithmetic of the widened
  extent: 0.15° of latitude over 0.21° × cos(36.165°) of longitude. `projectToView` derives it
  rather than hardcoding it, and a test asserts the extent corners map to the viewBox corners.
- **"Venue dots 3px / LIVE dots 4.5px" read as diameters**, so `r` is 1.5 and 2.25. Read as
  radii they would be 6px and 9px wide on a 320px canvas — with 96 dots inside a ~2km cluster
  that is a blob, not a map.
- **The map needed its own theme tokens.** The block describes the map over "a bare dark
  rectangle" and dots "white at 0.6", which is a dark-mode description of a page that also
  ships a light theme. Added `--map-bg` / `--map-dot` / `--map-river` / `--map-road` /
  `--map-label` / `--map-label-dim` in both schemes, honouring the intent (a low-contrast
  neutral dot on its own ground) rather than the literal white.
- **`.grid-inner a` = 2 × rows holds with rows collapsed**, which is how the criterion was
  measured. Opening a row adds that inline card's own two text buttons, so an open row makes
  it 2 × rows + 2 — expected, not a regression.
- **Six regions cannot be equal-weight at true scale.** Downtown holds 25 of 136 venues in
  ~1.5 km² while West holds 8 across a third of the canvas. The design intent asks for true
  scale, so the polygons keep it and the count sits under each label instead; the alternative
  was distorting the geography to equalise the tap targets.

## 2026-09-06 — BLOCK-hh-radar-fix3-20260906: v1.3 (zone/neighborhood filter, map, wide layout)

Per TJ's third-round feedback ("I would like to select and deselect neighborhoods. both
from a map of Nashville that has colored sections and a list at the top I can see it
having multiple in the space above and the map should be on the side. visible on both now
and day grid") and his follow-up ZONE MODEL ruling ("29 neighborhoods seems excessive. I
have a slight suggestion neighborhoods within zones if that's possible east/west/north/
south/Gulch/Germantown - open to the best way to break it down"). C1-C6 implemented per
the block's ZONE MODEL as the top-level control (8 zones, 21 hoods one tap deeper).

- **Canonical hood + zone keys (C1):** every venue now carries `hood` (one of 21 canonical
  keys) and `zone` (one of 8, derived via `logic.js#zoneOf` so the data file and the zone
  table can never disagree — `validateVenues` checks `zone === zoneOf(hood)`). Migration
  script: `data-src/assign_hood_zone.js`, run once against `venues.json`. Measured
  per-zone counts: downtown 25, gulch 27, north 13, east 12, south 11, west 10,
  franklin 18, outer 20 (136 total) — close to the block's own reviewer-tally estimates
  (25/27/13/12/11/8/19/21); the small deltas are expected from an eyeballed estimate vs.
  the precise C1 mapping rule, not a scope disagreement.
- **Filter model (C2):** `applyHoodFilter`/`ZONES`/`zoneOf`/`hoodKeys` in logic.js;
  `state.hoodSelected` (default: all) drives NOW, DAY GRID, the empty-state "next:" line,
  and the "N venues have nothing on `<day>`" footer identically. Persisted to
  `localStorage` (`hhradar-hoods`) via `serializeHoodSelection`/`deserializeHoodSelection`
  — an empty selection is a real "None" state, not reset to all; unknown saved keys are
  dropped silently.
- **Chips (C3):** one chip per ZONE (8, always visible, wrapping row, no horizontal
  scroll at 375px), each with a swatch/label/rolled-up count and a caret that reveals
  that zone's hood sub-chips. A zone chip is filled when all its hoods are selected,
  "indeterminate"-styled when some are, and toggles all its hoods at once; sub-chips
  toggle one hood. Counts are contextual (NOW: live-now; GRID: rows on the selected day).
- **Map (C4):** inline SVG Voronoi partition (`logic.js#voronoiCells`, Sutherland-Hodgman
  half-plane clipping, ~equirectangular projection) of the 11 "core" hoods (the
  downtown/gulch/north/east/south/west zones), colored by zone hue with hood tints;
  venue dots on top, brighter for live-now venues on the NOW tab. The 10 franklin/outer
  hoods render as a row of suburb tiles below the map instead of a cell — see the note
  below on why that split is by zone membership, not the stated bbox. Every cell/tile
  toggles the same `hoodSelected` set as the chips.
- **Layout (C5):** `.layout` is a flex row ≥900px (320px sticky sidebar holding the map +
  suburb tiles, then a content column, container capped at 1180px) and a flex column
  below 900px (chips, then a "Map" button that opens the same map as an inline panel —
  not a modal — under the chips). Replaces the old flat 640px-centered column and its
  blank left half at wide viewports.
- **v1.3 (C6).**

**Premises verified (measured):** live footer read v1.2 (P1); 29 distinct `neighborhood`
strings, no `hood` key yet (P1); `NEIGHBORHOOD_CENTROIDS` is 19 `{lat,lon,name}` entries
(P2, confirmed); body/container max-width was 640px at every viewport (P3, confirmed —
now replaced by `.layout`/`.sidebar`/`.content`); P4 ("reuse the same try/catch helper")
was half-right — localStorage access is an inline try/catch *pattern* repeated at each
call site (priority, grid-sort), not an extracted helper function; the new `hhradar-hoods`
key follows the same inline pattern rather than inventing a helper that didn't exist.

**Adaptations and things the block got wrong, called out rather than silently fixed:**
- **Dickson/Lewisburg never actually reachable by C1's literal rule.** The two venues at
  the block's named outlier coordinates ("Just Love Coffee - Dickson", "The Coffee House
  Lewisburg") already have a `neighborhood` field that exactly equals an *existing*
  centroid name ("Bellevue" and "Franklin/Cool Springs" respectively — an artifact of the
  original nearestNeighborhood fallback, which had no better option before these two
  towns had their own keys). C1's mapping rule checks "neighborhood equals a centroid
  name" before "anything unmapped → nearestNeighborhood + WARN", so applied literally,
  hood="Dickson"/"Lewisburg" would never be assigned to any venue at all. Added an
  explicit override by venue id (`ik-11286`, `ik-19233`) checked first — matching what
  the block clearly intended (it named these two exact coordinates) — documented in
  `data-src/assign_hood_zone.js`.
- **The core/suburb map split is by zone membership, not the stated bbox.** C4's bbox
  (lat 36.03-36.26) does not actually exclude Brentwood's centroid (36.0331) — it falls
  ~0.003° inside the box despite "Franklin & Brentwood" being one of the two zones the
  ZONE MODEL clearly intends as suburbs (paired with Franklin/Cool Springs, itself at lat
  35.93, well outside). Using raw bbox-containment would have split one zone's hoods
  across map-cell and suburb-tile treatment, breaking C4's own "every cell/tile toggles
  the matching chip" parity. Core = the 11 hoods in the downtown/gulch/north/east/south/
  west zones; suburb = the 10 hoods in franklin/outer. This is a `CORE_ZONE_KEYS`
  constant in logic.js, not a bbox test.
- **Thin-hood/thick-zone cell borders were simplified to uniform thin borders.**
  Computing true zone-boundary strokes needs polygon-union math across each zone's
  hoods, well beyond `voronoiCells`' ~60-line scope (and its Sutherland-Hodgman output
  doesn't retain which neighbor bounds which edge). Zone identity is conveyed by hue +
  per-hood tint alone; the river hint (explicitly optional in C4) is also omitted.
- **All/None live in the chip toolbar, not only inside the wide sidebar.** C5 describes
  the sidebar as containing "the map + suburb tiles + All/None"; putting the controls
  only there would hide them below the chips on narrow layouts unless the map drawer is
  open. Kept one instance, in the toolbar above the chips, visible at every viewport size.
- **'Downtown' (bare, no parenthetical) wasn't literally in C1's alias table** (only
  "Downtown (Fifth + Broadway)", "SoBro", and "SoBro / Pie Town" were). Its one venue
  (Brugada Kitchen & Bar) went through the nearestNeighborhood+WARN fallback rather than
  a silent alias addition — it resolves to Downtown/SoBro anyway (see the one lint
  warning `assign_hood_zone.js` prints).
- **Empty-state message improved, not in the block:** when the hood filter (not the
  clock) is why NOW shows nothing, the empty state now says so ("No happy hours match
  your selected neighborhoods...") instead of the pre-existing "No happy hours found in
  this dataset" line, which would have been actively misleading once a hood filter could
  cause a legitimate empty result.

**hood-vs-geometric-cell disagreement list (C4 cross-check, 4 of 98 core-hood venues):**
Chauhan Ale & Masala House (hand-set The Gulch, geometric cell Downtown/SoBro), City
Winery - Nashville (hand-set Downtown/SoBro, geometric cell The Gulch), JINYA Ramen Bar -
Nashville (hand-set The Gulch, geometric cell Downtown/SoBro), The Detroit Cowboy
(hand-set The Gulch, geometric cell Downtown/SoBro). All four sit exactly on the
Gulch/Downtown boundary, which real Nashvillians treat as blurry too; hand-set values were
left unchanged per the block's own instruction. Separately, the geometric cell agreed with
the existing haversine-based `nearestNeighborhood` for all 98/98 core-hood venues (0
disagreements) — the equirectangular projection isn't introducing distortion at this scale.

**Verified:** `node --test` 38/38 passing (14 new: hoodKeys/zoneOf/isCoreHood, applyHoodFilter
toggle/all/none, selection (de)serialize round-trip/unknown-key/empty-is-none/corrupt-input,
voronoiCells centroid-inside-own-cell/tiles-the-bbox-within-0.1%/every-real-core-venue-inside-
some-cell). `node validate.js` — 0 errors, same pre-existing lint warnings as v1.2, plus the
one new "Downtown" hood-fallback WARN from the migration script (expected, see above).
Verified live in a local static-server preview (375px and 1280px, `?now=` overrides):
chip/map/tile selection stays in sync in both directions; deselecting The Gulch on the map
removes JINYA, Chauhan, and Detroit Cowboy (and 7 more Gulch venues) from LIVE NOW and their
grid rows alike; the day-grid footer note recomputes off the filtered count (106 after
deselecting West + Outer suburbs, not the full 136); the sidebar stays sticky through a
2000px scroll at 1280px with no blank left half; no horizontal scroll at 375px with the map
drawer open; zero console errors in either layout.

## 2026-09-06 — BLOCK-hh-radar-fix2-20260906: v1.2 (card interaction, source button, isAllDay scope)

Per TJ's second-round feedback ("there should be an easy way to get to the link to the
happy hour info directly with another like an addional button next to the resturant -
instead of more it should just display the full thing. also if you click on the box
anywhere it should minimize it instead of clicking on the header.") and the reviewing
thread's own live measurements. C1-C5 implemented; see the block for full acceptance
criteria. Highlights:

- **Source button (C1):** every card now shows two always-visible action buttons beside
  the venue name — "HH info ↗" and "inKind ↗" — each a real `<a target="_blank">` with a
  ≥40×40px tap target. `logic.js#bestSourceUrl(venue, win)` picks the window's own source
  whose hostname matches the venue's official site (falling back to the first source, then
  the official site, then the inKind listing) so "HH info" opens the actual happy-hour page,
  not just the homepage. Both buttons (and the provenance "more" `<details>`) stop click
  propagation so tapping them never toggles the card.
- **Deals always in full (C2):** removed the "+N more" truncation entirely — every card
  lists its complete deal set, food-first, whether collapsed or expanded. Collapsed now
  means header + badges + the full deal list; expanded adds the window's area/schedule
  (`logic.js`-driven day/time line) and research provenance. Removed the now-redundant
  bottom "Official site / inKind" links (superseded by the always-visible C1 buttons) and
  the `max-height: 40vh` collapse cap (obsolete once collapsed cards show every deal — a
  15-deal card is simply as tall as it needs to be).
- **Whole card toggles (C3):** the entire card is the toggle — click/tap anywhere, plus
  keyboard Enter/Space (`role="button"`, `aria-expanded`, `tabindex="0"`). In the Day Grid,
  the inline card always renders expanded (no separate per-card collapse there); tapping it
  anywhere closes the whole inline panel, tapping the row again reopens it. Fixed a real bug
  found while wiring this up: `.grid-expanded` was a DOM *sibling* of `.grid-row`, not a
  descendant (`.grid-row` is a fixed-height flex timeline row that can't contain it), so
  `closest('.grid-row')` from inside an open grid card silently failed to find its venue.
  Wrapped both in a `.grid-row-group` so the click delegation resolves correctly.
- **isAllDay scope fix (C4), the reported regression:** `isAllDay` now gates BOTH of its
  rules (span ≥ 5h, or start < 14:00) on `kind === 'special'`. Previously the span rule
  applied to any window regardless of kind, so a long but perfectly real `happy_hour`
  window (Blue Sushi 11:00-18:30, 7.5h) was misclassified as "all-day" and excluded from
  "starting soon" / the NOW-view empty state's "next" pick. `?now=...T03:30` now correctly
  names "Blue Sushi - 5th & Broadway at 11am (Tuesday)" instead of Saint Anejo's later
  2pm slot.
- **v1.2 (C5):** footer bumped from `v1.1`.

**Verified live in a local static-server preview** (375px viewport, `?now=` overrides):
JINYA's card renders all 15 deals with no "+N more" anywhere in the DOM; clicking deal
text toggles `aria-expanded` and clicking either action button does not; the Day Grid
still fits the viewport with no horizontal scroll after the `.grid-row-group` change;
`node --test tests/windows.test.js` — 24/24 passing; `node validate.js` — 0 errors, same
pre-existing lint warnings as v1.1 (legitimate long menu parentheticals, unrelated to this
block).

**Bug found while confirming the live deploy, not in the block:** the first post-push
check of https://cumberlandworks.github.io/hh-radar/ hit `L.bestSourceUrl is not a
function` and a fatal-error screen — reproduced in a brand-new browser tab too, so not a
one-off. Cause (confirmed with `curl -I`): GitHub Pages serves both `index.html` and
`logic.js` with `cache-control: max-age=600`, and `<script src="logic.js">` had no
cache-busting query string. A browser that had fetched the old `logic.js` any time in the
prior 10 minutes kept using it even after fetching the new `index.html`, producing a
mixed v1.1-logic/v1.2-markup page — worse than the plain staleness the v1.1 footer-version
change was meant to make visible, because this block's index.html now calls a function
(`bestSourceUrl`) that only exists in the new `logic.js`, so the mismatch is a hard crash,
not just an old-looking page. Fixed by versioning the script tag
(`logic.js?v=1.2`, bumped alongside `APP_VERSION`), which forces a fresh fetch on any
version bump regardless of the old copy's remaining cache lifetime. Re-verified clean
after the fix; confirmed on the live site once its own cache window passed.

## 2026-09-05 — BLOCK-hh-radar-fix1-20260905: v1.1 (grid usability, NOW-view ranking, data hygiene)

Per TJ's first-look feedback ("there needs to be better sorting on the day grid and
a better way to scroll the day vs going all the way to the bottom") and the
reviewing thread's own measurements. All seven change groups (C1-C7) implemented;
see the block for full acceptance criteria. Highlights:

- **Day Grid (C1/C2):** rewritten to fit the viewport width with no horizontal
  scroll (blocks positioned by CSS %, not fixed px); day tabs + hour header now
  genuinely sticky while scrolling (see bug note below); rows are pruned to only
  those with a window on the selected day, with a "N venues have nothing on
  &lt;DAY&gt;" footer note; added a Time/Distance/Name sort control; tapping a row
  opens an inline card for that day's window(s).
- **NOW view (C3):** split into three ranked sections — Live now (soonest-to-end
  first), Starting soon (soonest-to-start first), All-day specials — and cards
  collapse to 3 deals + "+N more" by default (the Bar Mar card was ~1300px tall
  on a phone; now well under 40% of viewport height collapsed). Tap a card to
  expand the full deal list, links, and research notes.
- **Semantics (C4):** added `logic.js#isAllDay` — a window with a resolved span
  ≥5h, or a `kind: special` window starting before 14:00, is "all-day" and no
  longer allowed to win the NOW-view empty-state "next happy hour" pick or count
  as "starting soon" (`startsWithin`/`nextStart*` take `{excludeAllDay:true}`).
  Fixed the reported bug (`?now=...T03:30` no longer names an all-day mimosa
  deal as "next").
- **Data hygiene (C5):** rewrote 6 deal descriptions that had research
  commentary/provenance leaked into the menu text (moved to the window's own
  `notes`, which in most cases already had the full story); added a WARN-level
  lint for this pattern to `validateVenues`/`validate.js --strict` (37 residual
  hits are legitimate long menu-item parentheticals, not commentary — see
  README). Merged 51 North Taproom's two duplicated TUE/WED/FRI and SAT/SUN
  window-pairs into one each (9 windows → 7). "Hours conflict" badge now reads
  "No hours on file" for the two venues (Bar Mar, Butterfly) with no `hours`
  data at all.
- **Neighborhood (C6):** replaced the free-text heuristic on the 101
  auto-added venues with a nearest-centroid lookup over a 19-point Nashville-
  metro hand table (`logic.js#nearestNeighborhood`), marking those rows
  `neighborhood_source: "centroid"`. The original 35 inKind venues' hand-set
  neighborhoods are untouched. Fixes Bar Mar showing as "12 South" (now "The
  Gulch") and several venues showing as the bare metro name "Nashville".
- **Small (C7):** footer now shows `v1.1` (`app_version`) so a stale phone
  install is visible at a glance; still no service worker (confirmed), so this
  is a plain cache-bust, not a network-first SW change.

**Bug found during implementation, not in the block:** `html, body { overflow-x:
hidden }` (present since v1, meant to guard against the old grid's forced
horizontal overflow) silently breaks `position: sticky` for every descendant in
this WebKit-based environment — the app header and Now/Day-Grid tabs were never
actually sticking in v1, this just went unnoticed because nothing had scrolled
far enough to show it. Removed now that C1's rewritten grid no longer forces any
horizontal overflow. The same issue existed one level deeper (`#grid-wrap`'s
`overflow: hidden`, added to clip the rounded corners, broke the hour-header's
stickiness) — fixed by moving the sticky hour-header outside that clipping
container in the DOM.

**Discrepancy vs. the block's own C2 acceptance example, reported not silently
"fixed":** the block's accept line assumes the TUE grid tab (Time sort) opens
with a Blue Sushi 11:00 row first. In the actual data, several venues (Two
Hands' mimosa carafe, others) have an all-day-flagged window starting at 08:00
on Tuesdays, which legitimately sorts earlier under the literal C2 rule ("by
start time ascending") — the C2 spec doesn't say to exclude all-day windows
from the Day Grid's own row ranking (only C3/C4's NOW-view logic does that).
Excluding them from the grid ranking isn't a clean fix either: the span-based
half of `isAllDay` (≥5h) also flags several genuinely time-bound long happy
hours (Blue Sushi's own 11:00-6:30pm window is 7.5h), so filtering them out of
the grid's "earliest start" would demote Blue Sushi too, past a 2pm start.
Implemented C2 literally (no all-day filtering in the grid sort); flagging
this rather than silently overriding the spec in either direction.

## 2026-09-05 — STEP 0 interview (verbatim) + build

Per `BLOCK-hh-radar-build-20260905`, asked in one round before any file was written:

**Repo creation mechanism** (not in the original block — `gh` CLI and a stored GitHub
API token weren't available in this environment, only working SSH push access):
> "install what you need instead of using the browser"

Applied: downloaded the official `gh` CLI release binary from GitHub directly (no
Homebrew available), ran `gh auth login --web` device flow, TJ authorized it in a
browser. Used from then on to create the repo and enable Pages.

**A. Repo name/visibility/account** — hh-radar / public / cumberlandworks (Recommended)
**B. Backbar/Connie's branding** — "Yes — keep as inKind (Recommended)" — badged
"verify inKind credit on first visit"
**C. Verna's two overlapping windows** — "Yes, ship both (Recommended)"
**D. `special`-kind windows in NOW view** — "Yes, show with a "special" tag (Recommended)"
**E. Distance sort radius** — "Show everything, sorted by distance (Recommended)"
**F. Colour language / dark mode** — "Yes, use that (Recommended)" (full=food,
muted=drink-only; dark mode follows system)
**G. Add venues before v1 ships** — selected "Add venues before v1 ships" (declining
the block's own default of "No — v2"), then on follow-up:
> "all the ones possible"
**H. `?now=` debug override** — left unselected in the "remove it" option → default
kept (stays in the shipped page).

**Deviation from the block, said out loud:** G expands v1 scope well beyond the
locked "v1 = the 35 inKind venues only, do not gold-plate v1" decision — TJ's call to
make, and G's answer overrides it for this build. **Did not** build a separate
scraper: (1) a direct `curl` to inKind's map API from this
environment hung/timed out — same-origin browser fetch (the method the original
recon already used and validated) is what actually works; (2) for the other ~101 unflagged metro rows (65 distinct brands after
dedup), each brand was researched the same way as the original 35 — official site
first, then Nashville Guru + one more independent source, via ordinary web
fetches/searches, no special evasion. See the workflow run for the research pass and
counts actually added below.

**Research pass on the 65 unflagged brands (101 individual locations):** ran research
+ adversarial-verify agents per brand (official site → Nashville Guru → one more
source; a second pass agent re-checked each non-empty finding's cited sources before
it shipped). See `data-src/unflagged-research-results.json` for the raw per-brand
output. Brands found with no recurring happy hour/special were recorded with
`verified_no_hh: true`, `windows: []` — same as the original "Bad Idea" precedent, not
silently omitted.

**Neighborhood field for the auto-added batch** is a best-effort heuristic guess (not
hand-verified per venue like the original 35's `NEIGHBORHOOD` table) — cosmetic only,
does not affect window logic.

**Files added/changed:** `index.html`, `logic.js`, `validate.js`,
`tests/windows.test.js`, `manifest.json`, `icon-192.png`, `icon-512.png`,
`apple-touch-icon.png`, `README.md`, this file, `data-src/` (provenance from the
thinking thread + this session's unflagged-brand research).

## 2026-09-05 — BLOCK-hh-radar-build-20260905: v1 shipped

Live at https://cumberlandworks.github.io/hh-radar/. All acceptance criteria in the
block met (validator, tests, premises P1-P6, mobile viewport, console-error-free,
same-origin-only network). Full report delivered to TJ in the build session's
closing message.
