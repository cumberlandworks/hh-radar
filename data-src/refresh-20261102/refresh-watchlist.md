# Refresh watchlist (hh-radar v2)

Started 2026-11-04 in fix31; **rewritten 2026-12-08 by fix37** (the December re-check) with what is left. The monthly
refresh checks these first. Each zone run or refresh appends its own; when a refresh re-checks one, update its row (or
remove it) and say so in the CHANGELOG. fix37 settled, and so removed: Kokomo's and Granite City's re-check (still
closed, below), Silo and COA (off guide-only: Silo is on its own site now; COA's Golden Hour is gone, so COA left the
radar), the Prime + Proper, answer. and Miel hours mismatches (see "Settled in fix37"), and the Grandpa Bar image.

## Week-specific posts

`posted_week` at `confidence: "med"` (fix35 rule): no badge inside the week; after `to`, the badge returns with
"Posted schedule was for <from>–<to>". On re-check, update `posted_week` to the week then posted.

| Venue | Zone | id | Windows | Posted week (seen 2026-12-08) |
|---|---|---|---|---|
| Noble's Kitchen & Beer Hall (East) | east | nv-nobles-kitchen-and-beer-hall-east-974 | 0–7 (8 windows) | Dec 8–14, 2026; all 8 matched the new week |
| Germantown Pub | north | nv-germantown-pub-708 | 0–1 | Dec 8–14, 2026; no Thursday happy hour that week |
| Streetcar Taps and Garden (Germantown) | north | nv-streetcar-taps-and-garden-germantown-1325 | 0 | Dated days Dec 8–11 and Dec 14, 3–6pm; deals still from Nashville Guru |
| Pearl Diver (new in fix37) | east | ik-20004 | 0–1 | Dec 8–14, 2026; its specials page is a weekly schedule like Germantown Pub's. Wing Wednesday is listed again, so it recurs |
| Memories Bar & Grill (new in fix39) | rutherford | nv-memories-bar-and-grill-574 | 0–1 | Dec 10–16, 2026 (the venue's Specials page); happy hour 3–7 daily, no prices; Tuesday wings |
| Boro Bourbon & Brews (new in fix39) | rutherford | nv-boro-bourbon-and-brews-124 | 0–1 | Dec 9–15, 2026 (the venue's specials page); Monday has its own 4–6 deals |
| Parthenon Grille (new in fix39) | rutherford | nv-parthenon-grille-1962 | 0–1 | Oct 18–24, 2026: the specials page still shows only Sunday Oct 18 (happy hour, $7 appetizers after 3pm) and Wednesday Oct 21; already past when added, so the badge shows |
| Barrel House Restaurant and Bar (new in fix40) | wilson | nv-barrel-house-restaurant-and-bar-3950 | 0 | Dec 10–16, 2026 (the venue's Specials page lists five dated days, 2–6pm; closed Tuesdays); $5 wells and house wine, 2-for-1 drafts |

## Pre-2026 menus

| Venue | Zone | id | Window | Dated by |
|---|---|---|---|---|
| Lyra | east | nv-lyra-935 | 0 | Prices from the Spring 2025 happy-hour PDF (`Happy-Hour-Spring-2025.pdf`), still the only menu the site links (2026-12-08). Food $8/$6/$4, drinks $7 cocktails and drafts, $6 wine. `low` |
| answer. | west | nv-answer-132 | 0 | The "HH Menu 2020 to Print" PDF (modified 2025-03-04), still the only one linked (2026-12-08); it matches the window |
| Toot's West, Broad Street, South, Smyrna (new in fix39) | rutherford | nv-toots-west-4213, nv-toots-broad-street-860, nv-toots-south-2992, nv-toots-smyrna-301 | 0 | `Toots-Drink-Menu-2025.pdf` (40th anniversary, 1985–2025), toots.com's one drink menu: "Happy Hour 8PM to close every night", 2-for-1. The 2026 location menus (0826) are food menus. `low` |
| Cinco De Mayo Mexican Restaurant (Smyrna) (new in fix39) | rutherford | nv-cinco-de-mayo-mexican-restaurant-smyrna-820 | 0–4 | The "Drink Specials #1" flyer image (uploaded 2024/05) that Smyrna's "Daily Happy Hour" link opens. A second version (#2, higher prices) also exists on the site. `low` |

## Hours mismatch

| Venue | Zone | id | Happy hour | Posted hours | Status |
|---|---|---|---|---|---|
| Tailor | north | nv-tailor-620 | THU–SUN 16:30–close (Nashville Guru only) | Google: Thu–Sat 4:30–10pm, Sun 4:30–9pm; the venue's site says 4:30pm Living Room and a 6pm footer | Open: the happy hour still covers every open hour and only the guide has it |
| Brugada Kitchen & Bar | downtown | ik-9475 | Mon–Thu 4–6, Fri–Sat 3–5, Sun 4–6 (Google's "Happy hours" rows, re-read 2026-12-08) | The venue's site: Mon–Thu 4:30–9pm; Google: Mon–Thu 4–10pm | Kept as TJ ruled in v2.7.2 (hours stay the venue's; the card's heads-up line stays). The venue's site still doesn't mention a happy hour |
| Philippe Chow (new in fix37) | gulch | ik-9357 | Daily 4:30–6pm at the bar (the venue's menu page, Dec 2026) | 5pm daily (Google listing, checked 2026-10-25) | New: re-check the opening time; the bar likely opens before the dining room |
| Silo (new in fix37) | gulch | nv-silo-920 | Daily 10–11pm (the homepage flyer image) | The site's text: 6:30am–10pm most nights (Google: to 11pm Thu–Sat) | New: `low` with that reason |
| Parthenon Grille (new in fix39) | rutherford | nv-parthenon-grille-1962 | SUN 15:00–21:00 (the specials page, Oct 18 post) | The venue's home page: Sunday 10am–8pm | New: the window keeps the posted 9pm with a note; re-check with the week post |
| Cheba Hut Donelson (new in fix40) | southeast | nv-cheba-hut-donelson-329 | MON–FRI 15:00–18:00 (the hut's own page, no prices) | The hut's page: Mon–Thu 11am–10pm, Fri–Sat 11am–11pm, Sun 11am–9pm; Google (2026-12-10): an hour earlier Mon–Fri | New: hours kept as the venue posts them (med); re-check both |

### Settled in fix37
- Prime + Proper: the venue's site says "Bar opens at 4pm daily", and Google lists happy hours daily from 4pm. Hours now
  open at 16:00 with an `hours_notes` line.
- answer.: Google's listing opens at 4:15pm Mon–Sat with happy hours 4:15–6pm. Hours now open at 16:15 (closing times
  from the venue's site), with an `hours_notes` line.
- Miel: Google's listing opens at 4:30pm Tue–Fri with happy hours 4:30–6pm. Hours now open at 16:30 Tue–Fri, with an
  `hours_notes` line.

## Couldn't re-check in December (fix37)

`confidence: "low"` with a `verify_reason` that starts "Couldn't re-check in Dec 2026". The fetch tools and a browser
both failed on these; check them first next time (socials in a signed-in browser may help).

| Venue | Zone | id | Window | What blocked it |
|---|---|---|---|---|
| Chauhan Ale & Masala House | gulch | ik-14558 | 0 | Its menus show no happy hour any more (Brunch, Dinner, Beverages); not enough to call it gone |
| JoJo's Fish House | outer | ik-14947 | 0 | The source post is behind Instagram's age/login wall; the venue's hours page shows every day "Closed" (Google: open daily) |
| Single Tree BBQ | outer | ik-18632 | 0 (lunch) | The menu page renders only Snacks |
| Vintage Vine 100 | franklin | ik-13745 | 0 | Its happy-hour page is a placeholder ("Content coming in a future build phase") |
| Ramone's Oyster Bar & Citrus Club | south | nv-ramones-oyster-bar-and-citrus-club-625 | 0, 1 | The site redirects to a rooftop page with no happy hour; no Google panel of its own (it's the rooftop bar inside Mercado) |
| JBJ's Nashville | downtown | ik-14440 | 2, 3 | Game-day specials and the Bottoms Up Brunch aren't on its site or OpenTable; socials not checked |
| The Side Piece Nashville | downtown | ik-17384 | 0 | The happy-hour flyer is gone from its site; Facebook is a login wall |
| WeHo Provisions Co | south | nv-weho-provisions-co-601 | 0 | Temporarily closed (below) |

Also `low` with a reason from this re-check: JWB Grill (the venue posts 5–7pm but no deals; the deals are from an older
guide listing), Pinewood Social (its page says both Mon–Thu and every day), Mr. J's Original Nashville and Franklin (the
specials page no longer gives days or times), Present Tense (times but no days), Martha My Dear (deals from the venue,
times from the guide).

**Venue hours not re-checked** (own site refused the fetch tools; left as they were): Kayne Prime, Moto, Saint Anejo,
Virago, Nacho Daddy, The Mockingbird, The Hampton Social, 360 Bistro, True Food Kitchen, Sedona Taphouse, P.F. Chang's.

## inKind link has no venue page (v2.7.1, TJ 2026-11-04)

Kayne Prime (`ik-9315`), Moto (`ik-9316`), Saint Anejo (`ik-9314`), Virago (`ik-9318`) and Brugada (`ik-9475`) are on the
roster, Open and selling (2026-12-08). `mstreet.inkind.com` and `brugadakitchenandbar.inkind.com` still land on inKind's
generic download page (re-opened 2026-12-08), so `inkind_app_only` stays. At each roster pull, open the link; once it
shows the venue's page, take the flag off.

## Temporarily closed

Not on the radar (TJ's rule, 2026-11-04: not added while closed). Re-check at the next refresh; research the happy hour
if one reopens.
- Kokomo Trading Company, 158 Front St #100, Franklin: Google "Temporarily closed" (re-read 2026-12-08); its own site and
  Yelp still show hours; no reopening date.
- Granite City Food & Brewery, 1864 W McEwen Dr, Franklin: Google "Temporarily closed" (2026-12-08); a Yelp result says
  it is scheduled to reopen **January 31, 2027**.
- Curio Brewing Company, 216 Noah Dr #140, Franklin: Google "Temporarily closed"; the Noah Dr taproom closed July 29,
  2026 and a new location is promised, still with no address (2026-12-08).

On the radar with a `temp_closed` range (open-ended; the card says "Temporarily closed"):
- Playdate (`ik-14442`, south): the home page says "CLOSED FOR THE SEASON", no reopening date (seen 2026-12-08).
- WeHo Provisions Co (`nv-weho-provisions-co-601`, south): "temporarily closed as of Monday, December 7th, to focus on
  TheMixRoom", no reopening date (seen 2026-12-08).

## Closing

- Henrietta Red (`nv-henrietta-red-1200`, north): closes when its lease ends in **April 2027** (What Now Nashville
  2026-11-04; Nashville Post, Scene, Tennessean, WKRN Nov 3–4). Open with no banner on 2026-12-08. Remove it once a source
  gives the last day and it has passed.

## Near misses (not low, but worth a look)

- Mojo's Tacos (`nv-mojos-tacos-230`, franklin): the home page's "Happy Hour Monday-Friday 3-6" still names no location;
  the site lists a Franklin Road location at 230 Franklin Rd (the Factory) whose hours match. Med.
- Sportsman's Grille (`nv-sportsmans-grille-1640`, franklin): "Happy Hour (2-6 PM daily)" still sits under "Locations in
  Brentwood & Nashville". Med.
- Grandpa Bar (`ik-11135`, north): fix37 read the menu image: "Happy Hour 3-6PM", cocktails $9, wine $8, Coors Banquet
  $4, matching the radar; the image gives no days (the days are from the 2026-09-05 pass). Med.
- STK Nashville: its pages list a late-night happy hour the radar doesn't have, with two different times (Sun–Thu 9–11pm
  and Fri–Sat 10pm–12am on one page; Sun–Thu 10pm–close on the other). Not added.
- Turkey and The Wolf Icehouse (`nv-turkey-and-the-wolf-icehouse-800`): `official_site` is the New Orleans shop's site;
  the Nashville Icehouse needs its own.
- Black Tap (`ik-12184`) and Music Row Bar & Grill (`ik-18564`): their only re-check sources were a 2023 press article
  and a media article, so their dates were left as they were.
- The Salty - 12 South (`ik-10736`): the brand's locations page still says "coming soon!", but Google shows it open
  (opened May 2025). Nothing to change.
- Guide-only windows: 44 left after fix37 switched 20 to a venue source (24 non-inKind, 20 inKind; fix34 #18 counted
  about 35 and 20).
- fix39 (Murfreesboro & Smyrna, 2026-12-10):
  - Hank's Honky Tonk (not added): times only in The Murfreesboro Pulse's round-up published 2026-06-04, with no confirmed
    mark (brief step 3, strict reading). If TJ counts a 2026 publish date as confirmed, it is two low windows (Mon–Tue 3–6,
    Wed–Sun 2–6, no deals) in `research/rutherford/batch1-out.json`.
  - Red Robin Murfreesboro (not added): its location page is Forbidden to every tool, Chrome included; search extracts of it
    say "every weekday for Happy Hour from 3-6pm". Re-try the page next refresh.
  - Cedar Glade Brews (`nv-cedar-glade-brews-906`): the site says both "$2 off all CGB pints, Tue–Thu 4–6" and "half priced
    CGB pints Wed and Thu 4–6"; the window has the first. Google's listing has a "Happy hours 4–6 PM" row. Med.
  - The Boulevard Bar and Grill (not added): its weekend poster's alt text is "Happy Hour promotional poster", but the
    poster is champagne and bloody marys until 2pm and domestic bottles all day, Saturday and Sunday. No times posted.
  - Toot's daily specials on toots.com (e.g. $3 domestic bottles one weekday, $4 import bottles another) are not on the
    radar: the run took the happy hour only (brief step 6: specials only from the same source, not looked for).
- fix40 (Mt. Juliet & Lebanon, Hendersonville & Gallatin, Antioch, Hermitage & Donelson, 2026-12-10):
  - Jonathan's Grille Smyrna (160 W Sam Ridley Pkwy) and Murfreesboro (2911 Medical Center Pkwy): the chain's locations
    page lists both, and its one specials page covers them, but they are in the rutherford zone fix39 ran (fix39's
    discovery set Jonathan's aside as "other town"). Not added in fix40 (out of scope): an addendum or the next refresh
    can add them with `fixes_common.jonathans`. Lebanon (100 Barton Village Blvd) is "COMING SOON!".
  - Jonathan's Grille (Franklin, `nv-jonathans-grille-7135`): its record (fix33, from `daily-specials-1`) has the late-night
    window as a special and Ladies Night as a note with no details; the page now says "LATE NIGHT HAPPY HOUR" and posts
    Ladies Night's $8 items. Re-check it against fix40's three locations next refresh.
  - Pooky Janes Kitchen & Pub (Old Hickory, not added): the only happy-hour source is a 2025 Nashville CVB press release
    (Wed–Fri 3–7, $1 off beer, wine and wells); its own site and Instagram show none. If it posts one, add it.
  - AJ's Restaurant (Opry Mills, not added): only Simon's mall page lists a happy hour (weekdays 2–5, half-off small
    plates, draft beer and house wine); not the venue's own page.
  - Red Robin Mt. Juliet (not added): the location page is Forbidden (403), as fix39's Murfreesboro one was.
  - Dave & Buster's (`nv-dave-and-busters-540`): the location page's fine print says times and offers vary by location
    and gives two different offer lists; only the $5 22 oz domestic draft (in both) is listed. Google's "Happy hours"
    rows (Mon/Thu 4–7 and 10pm–12am, Fri 4–7, Sun 10pm–12am) agree with the times.
  - Saltgrass Steak House (`nv-saltgrass-steak-house-514`): times but no deals; the chain's bar page says prices vary by
    location. Its online-order menu loaded only an empty shell for the fetch tools.
  - Cheba Hut Donelson: an Atly listing says "$1 off drafts every Monday through Friday" (third party, no hours); the hut's
    own page posts no prices. The site answers the fetch tools with HTTP 429.
  - Lyncoya Cafe (Hendersonville, not added): an aggregator claims half-price wine 4–6 weekdays; its own menu shows none.
  - Calabria Brickoven Pizzeria (Mt. Juliet, not added): OpenTable lists "happy hour" as a feature with no times.
  - Hooters Hermitage (not added, no happy hour found) was listed as temporarily closed on a search result; not
    re-checked. Logan's Roadhouse Antioch: an aggregator says permanently closed (undated).
  - Sam's Sports Grill (Hendersonville) is now Sam's Place (samsplace.net); no happy hour on its specials page.
