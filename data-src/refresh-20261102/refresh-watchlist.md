# Refresh watchlist (hh-radar v2)

Started 2026-11-04 in fix31; **rewritten 2026-12-22 by fix41** (the holiday drift check) with what is left. The monthly
refresh checks these first. Each zone run or refresh appends its own; when a refresh re-checks one, update its row (or
remove it) and say so in the CHANGELOG. fix41 settled, and so removed: Philippe Chow's opening time, The Side Piece,
Chauhan, Mojo's Tacos, Cheba Hut's hours, 360 Bistro, The Hampton Social, The Mockingbird, Kayne Prime, Moto, both Red
Robins (their pages load now and post no happy hour), Pooky Jane's (added), Jonathan's late-night windows, and Turkey and
The Wolf's `official_site`.

## First week of January

Things that turn over at New Year; the next refresh starts here.
- Nicky's Coal Fired Pizza (`ik-5323`): all specials are paused through December 31 (its Instagram); see if they return
  as they were (Mon–Fri 5–6pm, $5 and $10 lists).
- The dated `temp_closed` ranges and `paused` dates from December 2026 are inert once past. Clear them out at the refresh.
- `HOLIDAY_NOTE` in `logic.js` stops showing after January 2, 2027. Nothing to do unless it is wanted for another holiday.
- Green Brier Distillery's restaurant says "closed for the holidays" with no dates, so nothing was entered.
- The week posts below end December 25–28.

## Week-specific posts

`posted_week` at `confidence: "med"` (fix35 rule): no badge inside the week; after `to`, the badge returns with
"Posted schedule was for <from>–<to>". On re-check, update `posted_week` to the week then posted.

| Venue | Zone | id | Windows | Posted week (seen 2026-12-22) |
|---|---|---|---|---|
| Noble's Kitchen & Beer Hall (East) | east | nv-nobles-kitchen-and-beer-hall-east-974 | 0–7 | Dec 22–28, 2026 |
| Germantown Pub | north | nv-germantown-pub-708 | 0–1 | Dec 22–28, 2026 |
| Streetcar Taps and Garden (Germantown) | north | nv-streetcar-taps-and-garden-germantown-1325 | 0 | Dec 22–28, 2026; deals still from Nashville Guru |
| Pearl Diver | east | ik-20004 | 0–1 | Dec 21–25, 2026; Wing Wednesday now ends at 6pm |
| Memories Bar & Grill | rutherford | nv-memories-bar-and-grill-574 | 0–1 | Dec 22–28, 2026 |
| Boro Bourbon & Brews | rutherford | nv-boro-bourbon-and-brews-124 | 0–1 | Dec 22–28, 2026 |
| Barrel House Restaurant and Bar | wilson | nv-barrel-house-restaurant-and-bar-3950 | 0 | Dec 23–28, 2026 |
| Parthenon Grille | rutherford | nv-parthenon-grille-1962 | 0–1 | Dec 23 and 27, 2026: two newer posts match the October ones. TJ: it stays, with its badge |

## Old menus

| Venue | Zone | id | Window | Dated by (still the only one linked, 2026-12-22) |
|---|---|---|---|---|
| Lyra | east | nv-lyra-935 | 0 | The Spring 2025 happy-hour PDF. `low` |
| answer. | west | nv-answer-132 | 0 | The "HH Menu 2020 to Print" PDF (modified 2025-03-04). `low` |
| Toot's West, Broad Street, South, Smyrna | rutherford | nv-toots-west-4213, nv-toots-broad-street-860, nv-toots-south-2992, nv-toots-smyrna-301 | 0 | The 2025 drink menu PDF. `low` |
| Cinco De Mayo (Smyrna) | rutherford | nv-cinco-de-mayo-mexican-restaurant-smyrna-820 | 0–4 | Two 2024 flyers with different prices; the page links the first. `low` |

## Hours mismatch

| Venue | Zone | id | Happy hour | Posted hours | Status |
|---|---|---|---|---|---|
| Tailor | north | nv-tailor-620 | THU–SUN 16:30–close (Nashville Guru only) | Opens 4:30pm | The guide is still the only source |
| Brugada Kitchen & Bar | downtown | ik-9475 | Mon–Thu 4–6, Fri–Sat 3–5, Sun 4–6 (Google's "Happy hours" rows, read again 2026-12-22) | The venue's site: Mon–Thu from 4:30pm | Kept as TJ ruled in v2.7.2 |
| Silo | gulch | nv-silo-920 | Daily 10–11pm (the flyer) | To 10pm most nights | `low` with that reason |
| Parthenon Grille | rutherford | nv-parthenon-grille-1962 | SUN 15:00–21:00 | Home page: Sunday to 8pm | Kept at the posted 9pm |
| The Side Piece | downtown | ik-17384 | Tue and Wed fall outside its hours | See the record | Times are the venue's; the card's heads-up line shows |

## Couldn't re-check in December (fix41)

`low` with a reason. The fetch tools and the browser both failed to show the happy hour.

| Venue | Zone | id | Window | What blocked it |
|---|---|---|---|---|
| Bavarian Bierhaus | southeast | nv-bavarian-bierhaus-121 | 0 | Its specials page is a placeholder; a search snippet still shows the old offer |
| Black Tap | downtown | ik-12184 | 0 | Its happy-hour pages now redirect to burger pages and the Nashville menu has no happy hour. **Last confirmed in 2023: likely gone; take it off if January shows nothing** |
| P.F. Chang's | franklin | nv-p-f-changs-439 | 0 | The deals match the chain's menu; no times posted for this location |
| The Herban Perk & Pantry | downtown | ik-18919 | 0 | The site is a placeholder; recent posts don't mention it |
| Vintage Vine 100 | franklin | ik-13745 | 0 | Its happy-hour page is a placeholder |
| WeHo Provisions Co | south | nv-weho-provisions-co-601 | 0 | Temporarily closed (below) |

**Sources that disagree or leave something out** (also `low`):
- Pinewood Social (`nv-pinewood-social-33`): the page says both Mon–Thu and every day.
- Mr. J's Original, Nashville and Franklin (`ik-16869`, `ik-16870`): the specials page gives no days or times.
- Present Tense (`ik-10507`), JoJo's Fish House (`ik-14947`), Single Tree BBQ lunch (`ik-18632`): no days posted.
- Martha My Dear (`nv-martha-my-dear-2503`): deals from the venue, times from the guide.
- JWB Grill (`nv-jwb-grill-425`): the venue posts 4–6pm but no deals.
- Ramone's (`nv-ramones-oyster-bar-and-citrus-club-625`): Mon–Thu, but the same page says "Closed Mondays".
- ZuZu (`ik-19427`): 5–7pm on the page, 5–6pm in its FAQ.
- JBJ's (`ik-14440` window 2): the football specials are only on Visit Music City.
- Germantown Cafe (`ik-13246`): Monday and Saturday end times differ between the venue and Nashville Guru.

## inKind link has no venue page (v2.7.1, TJ 2026-11-04)

Kayne Prime (`ik-9315`), Moto (`ik-9316`), Saint Anejo (`ik-9314`), Virago (`ik-9318`) and Brugada (`ik-9475`) are on the
roster, open and selling (2026-12-22). `mstreet.inkind.com` and `brugadakitchenandbar.inkind.com` still land on inKind's
generic page, so `inkind_app_only` stays. At each roster pull, open the link; once it shows the venue's page, take the
flag off. 615chuTNey (`ik-14555`) is on the roster but permanently closed on Google: leave it out.

## Temporarily closed

Not on the radar (TJ's rule, 2026-11-04: not added while closed). All three still "Temporarily closed" on Google
(2026-12-22). Re-check at the next refresh; research the happy hour if one reopens.
- Kokomo Trading Company, 158 Front St #100, Franklin: no reopening date.
- Granite City Food & Brewery, 1864 W McEwen Dr, Franklin: tentatively **January 31, 2027**.
- Curio Brewing Company, 216 Noah Dr #140, Franklin: a new location is promised, no address yet.

Not open yet: Jonathan's Grille Lebanon (100 Barton Village Blvd), "COMING SOON!". Add it when it opens.

On the radar with an open-ended `temp_closed` range: Playdate (`ik-14442`, south, closed for the season) and WeHo Provisions
Co (`nv-weho-provisions-co-601`, south, since December 7). Both still closed on 2026-12-22, no reopening date.

## Closing or moving

- Henrietta Red (`nv-henrietta-red-1200`, north): closes when its lease ends in **April 2027**. Remove it once a source
  gives the last day and it has passed.
- The Listening Room Cafe (`nv-the-listening-room-cafe-618`): plans a move to 801 Ewing Ave, no date. Update the address
  when it happens.

## TJ's standing calls (2026-12-22; don't reopen)

Hank's Honky Tonk stays out. Parthenon Grille stays, with its badge. Jonathan's Tuesday all-day stays a happy hour. Dave &
Buster's and Cheba Hut Donelson stay as they are.

## Near misses (not low, but worth a look)

- Sportsman's Grille (`nv-sportsmans-grille-1640`, franklin): "Happy Hour (2-6 PM daily)" sits under "Locations in
  Brentwood & Nashville". Med.
- Grandpa Bar (`ik-11135`, north): the menu image gives no days (they are from the 2026-09-05 pass). Med.
- STK Nashville: its pages still give two different times for a late-night happy hour. Not added.
- Music Row Bar & Grill (`ik-18564`): from a May 2026 article; OpenTable gives different times. `low`.
- Cajun Steamer Franklin (`ik-13452`): follows the menus page; an older PDF linked from the location page has fewer deals.
- Windows only a third party confirms: 54 (their dates were left alone). The list: `skip_window` entries in
  `../refresh-20261222/research/recheck/overrides.json`.
- fix39 (Murfreesboro & Smyrna, 2026-12-10):
  - Cedar Glade Brews (`nv-cedar-glade-brews-906`): the site says both "$2 off all CGB pints, Tue–Thu 4–6" and "half priced
    CGB pints Wed and Thu 4–6"; the window has the first. Google's listing has a "Happy hours 4–6 PM" row. Med.
  - The Boulevard Bar and Grill (not added): its weekend poster's alt text is "Happy Hour promotional poster", but the
    poster is champagne and bloody marys until 2pm and domestic bottles all day, Saturday and Sunday. No times posted.
  - Toot's daily specials on toots.com (e.g. $3 domestic bottles one weekday, $4 import bottles another) are not on the
    radar: the run took the happy hour only (brief step 6: specials only from the same source, not looked for).
- fix40 (Mt. Juliet & Lebanon, Hendersonville & Gallatin, Antioch, Hermitage & Donelson, 2026-12-10):
  - AJ's Restaurant (Opry Mills, not added): only Simon's mall page lists a happy hour (weekdays 2–5, half-off small
    plates, draft beer and house wine); not the venue's own page.
  - Saltgrass Steak House (`nv-saltgrass-steak-house-514`): times but no deals; the chain's bar page says prices vary by
    location. Its online-order menu loaded only an empty shell for the fetch tools.
  - Lyncoya Cafe (Hendersonville, not added): an aggregator claims half-price wine 4–6 weekdays; its own menu shows none.
  - Calabria Brickoven Pizzeria (Mt. Juliet, not added): OpenTable lists "happy hour" as a feature with no times.
  - Hooters Hermitage (not added, no happy hour found) was listed as temporarily closed on a search result; not
    re-checked. Logan's Roadhouse Antioch: an aggregator says permanently closed (undated).
  - Sam's Sports Grill (Hendersonville) is now Sam's Place (samsplace.net); no happy hour on its specials page.
