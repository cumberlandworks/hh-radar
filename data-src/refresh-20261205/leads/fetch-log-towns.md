# Fetch log: town-zone leads (fix38 C2, 2026-12-09)

Method: as fix27 C1 and fix33, leads only (name, town, address, site, the guide page), no deal text. Five Sonnet agents
(`BRIEF-town-leads.md`): one per zone with WebSearch/WebFetch (Nashville Guru, local outlets, visitor bureaus), and one in
TJ's Chrome for Happy Hopper's city directories and OpenTable's city pages (both refuse fetch tools). The five town leads
fix33 set aside (`refresh-20261102/leads/outer-skipped.json`) are read too. `build_town_leads.js` merges one row per
location, dedupes against every listed venue (same normalized name, or same street with a similar name; with no street,
only in the same zone), and zones each lead by the town or ZIP its address gives (`hood_zone.js townHoodFor`), else the
town the page is for. No email or personal info was sent.

## Pages, as read

| File | Source | Page | Read how | OK | Leads taken | Note |
|---|---|---|---|---|---|---|
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/murfreesboro | chrome | yes | 16 | Lists ~170 venues; only the 16 with 'View N Deals' taken; others are 'Suggest Deal' (no deals listed). Cloudflare check auto-passed. |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/smyrna | chrome | yes | 1 | 1 venue with deals |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/la-vergne | chrome | no | 0 | 404; /lavergne also 404 |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/mt-juliet | chrome | no | 0 | 404; /mount-juliet also 404 |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/lebanon | chrome | yes | 0 | page loads, no venue with deals |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/hendersonville | chrome | yes | 1 |  |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/gallatin | chrome | yes | 1 |  |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/antioch | chrome | yes | 0 | page loads, no venue with deals |
| chrome-hh-ot.json | hh | https://happyhopper.app/restaurant-directory/tennessee/hermitage | chrome | yes | 0 | page loads, no venue with deals |
| chrome-hh-ot.json | ot | https://www.opentable.com/features/best-happy-hour-restaurants-murfreesboro-tennessee-tn | chrome | no | 0 | 404. Same URL pattern 404 for smyrna, mount-juliet, mt-juliet, lebanon, hendersonville, gallatin, antioch, hermitage, la-vergne (and nashville). One search 'mur |
| web-rutherford.json | guru | https://www.nashvilleguru.com/happy-hours | webfetch | yes | 0 | Only 12 South Nashville venues; no Rutherford towns |
| web-rutherford.json | guru | https://nashvilleguru.com/best-nashville-happy-hours-and-specials | webfetch | yes | 0 | Nashville neighborhoods only |
| web-rutherford.json | local | https://boropulse.com/?p=58843 | webfetch | yes | 1 | Dated 2017-12-14; old |
| web-rutherford.json | local | https://boropulse.com/?p=68746 | webfetch | no | 1 | WebFetch 404; Bar Louie taken from search snippet |
| web-rutherford.json | cvb | https://www.visitrutherfordtn.com/ | webfetch | yes | 0 | No happy hour listing |
| web-rutherford.json | cvb | https://visitrutherfordtn.com/eat-and-drink/ | webfetch | yes | 0 | No happy hour mentions on page 1 (8 more pages not read) |
| web-rutherford.json | other | https://www.atly.com/united-states/tennessee/murfreesboro/best-bar-food | webfetch | yes | 7 | Atly listing aggregator |
| web-rutherford.json | other | https://www.atly.com/united-states/tennessee/smyrna/best-bar-food | webfetch | yes | 3 |  |
| web-rutherford.json | other | https://www.atly.com/united-states/tennessee/smyrna/best-bar-lunch-spot | webfetch | yes | 0 | Duplicates of Smyrna page |
| web-rutherford.json | other | https://www.opentable.com/features/best-happy-hour-restaurants-murfreesboro-tn | webfetch | no | 0 | Timeout; OpenTable is browser agent's job |
| web-southeast.json | guru | https://nashvilleguru.com/best-nashville-happy-hours-and-specials | webfetch | yes | 1 | Only Bavarian Bierhaus (Opry Mills) in the zone; confirmed Oct 27, 2026; no address given. |
| web-southeast.json | guru | https://nashvilleguru.com/neighborhoods | webfetch | yes | 0 | 21 neighborhoods, none in the southeast zone. |
| web-southeast.json | guru | https://nashvilleguru.com/neighborhoods/donelson/happy-hours | webfetch | no | 0 | No Donelson page exists; the fetch returned 12 South content. |
| web-southeast.json | guru | https://nashvilleguru.com/neighborhoods/music-valley/happy-hours | webfetch | no | 0 | No such page; returned 12 South content. |
| web-southeast.json | guru | https://nashvilleguru.com/happy-hour | webfetch | yes | 0 | 12 South only. |
| web-southeast.json | other | https://nashvillego.com/happy-hours | webfetch | yes | 1 | Music Valley: Bavarian Bierhaus only. No Donelson, Antioch, Hermitage, Old Hickory listings. |
| web-southeast.json | cvb | https://www.visitmusiccity.com/explore-nashville/neighborhoods/opryland-music-valley | webfetch | yes | 0 | No happy-hour venues named. |
| web-southeast.json | other | https://www.simon.com/mall/opry-mills/stores/management-office/stream/discover-happy-hour-at-opry-mills-6288714 | webfetch | no | 6 | Direct fetch got HTTP 307 redirect with no body. Venue names come from a WebSearch summary of this page, not read directly. Undated. |
| web-southeast.json | other | https://www.atly.com/united-states/tennessee/nashville/donelson/best-bar | webfetch | yes | 1 | Cheba Hut and Chili's mention happy hour; Chili's already counted from Opry Mills page. No addresses. |
| web-southeast.json | other | websearch: happy hour Donelson / Antioch / Hermitage / Old Hickory | webfetch | yes | 0 | No local-outlet guide found for these towns. Unused: unnamed Italian restaurant at 4613 Lebanon Pike, Hermitage (Foursquare tip, name not shown); The Second Fid |
| web-sumner.json | guru | https://nashvilleguru.com/best-nashville-happy-hours-and-specials/all-happy-hours-today | webfetch | yes | 0 | Nashville neighborhoods only; no Hendersonville/Gallatin. |
| web-sumner.json | guru | https://nashvilleguru.com/best-nashville-happy-hours-and-specials | webfetch | yes | 0 | Greater Nashville group has only Bavarian Bierhaus and Game Terminal; no Sumner towns. |
| web-sumner.json | guru | https://nashvilleguru.com/neighborhoods | webfetch | yes | 0 | No Hendersonville, Gallatin or Sumner area. |
| web-sumner.json | other | https://opentable.com.au/features/best-happy-hour-restaurants-hendersonville-tn | webfetch | no | 0 | Fetch timed out twice (.com.au and .com). Skipped per brief. |
| web-sumner.json | cvb | https://www.visitsumnertn.com | webfetch | yes | 0 | No happy hour mentioned; links to /sips-brews/ and /entertainment/. |
| web-sumner.json | cvb | https://visitsumnertn.com/sips-brews/ | webfetch | yes | 0 | Names Half Batch Brewing only; no happy hour stated. |
| web-sumner.json | other | https://www.puckettsrestaurant.com/hendersonville | webfetch | yes | 0 | Page says the Hendersonville location has closed; excluded. |
| web-sumner.json | other | https://www.yelp.com/search?find_desc=Happy+Hour&find_loc=Hendersonville%2C+TN | webfetch | no | 0 | HTTP 403. Yelp names taken only from WebSearch result summaries (Yelp 2026 roundups), not read directly. |
| web-sumner.json | other | https://www.atly.com/united-states/tennessee/gallatin/best-bar | webfetch | no | 0 | Not fetched; search summary names no venues. Unreliable. |
| web-sumner.json | local | web search (Hendersonville Standard, Sumner County Source, Main Street Media, Gallatin News) | webfetch | no | 0 | Searches returned no happy-hour guide from any named local outlet. |
| web-wilson.json | guru | https://nashvilleguru.com/best-nashville-happy-hours-and-specials | webfetch | yes | 0 | No Mt. Juliet or Lebanon listings; all Nashville neighborhoods. Search also found none. |
| web-wilson.json | cvb | https://www.visitlebanonwilsontn.com | webfetch | no | 0 | Domain does not resolve. Searches found no CVB happy-hour page. |
| web-wilson.json | local | https://mtjulietbuzz.beehiiv.com/p/4-15-8323 | webfetch | yes | 0 | Pooky Janes Kitchen & Pub, on Lebanon Rd in Old Hickory (not a Wilson town); listed under other_town. |
| web-wilson.json | other | https://startpage.mapquest.com/us/tennessee/barrel-house-restaurant-and-bar-519881811 | webfetch | yes | 1 | Features list includes happy hour specials. |
| web-wilson.json | other | https://locations.redrobin.com/tn/mtjuliet/703 | webfetch | no | 0 | HTTP 403. Lead taken from a web search snippet that described a weekday happy hour. |
| web-wilson.json | other | https://www.mapquest.com/us/tennessee/jonathans-grille-527231297 | webfetch | no | 0 | Page empty. Lead taken from search snippets that mention daily happy hour deals. |
| web-wilson.json | other | https://www.toasttab.com/local/lebanon-tn-restaurants/best-bars-lounges-beer-wine-and-cocktails | webfetch | no | 0 | HTTP 403. Snippets did not mention happy hour. |
| web-wilson.json | other | https://www.opentable.com/features/best-happy-hour-restaurants-mount-juliet-tn | webfetch | no | 0 | Timed out. OpenTable is the browser agent's source anyway. |

## Counts

Raw rows 67 (incl. 5 from fix33), merged locations 63, already listed 0, other towns 2, unzoned 1.

| Zone | Leads | By hood | By source |
|---|---|---|---|
| rutherford | 32 | Murfreesboro 26, Smyrna 5, La Vergne 1 | hh 17, local 2, ot 2, other 14 |
| wilson | 4 (< 10) | Mt. Juliet 4, Lebanon 0 | ot 1, other 3 |
| sumner | 18 | Hendersonville 16, Gallatin 2 | hh 2, other 16 |
| southeast | 8 (< 10) | Antioch 0, Hermitage 1, Donelson & Opry Mills 7 | guru 1, other 8 |

Sources: `hh` Happy Hopper, `guru` Nashville Guru, `ot` OpenTable, `local` a local outlet, `cvb` a visitor bureau,
`other` anything else (mostly Atly aggregator pages, and search-result summaries of Yelp and the Simon Opry Mills page:
treat those as weak until a zone run confirms them from the venue).

## What blocked it

- **OpenTable:** every `features/best-happy-hour-restaurants-<city>-tennessee-tn` page 404s (Murfreesboro, Smyrna, Mt. Juliet,
  Lebanon, Hendersonville, Gallatin, Antioch, Hermitage, La Vergne, even Nashville); a search gave only a generic results
  page. The OpenTable leads here are the three fix33 took from the Franklin page.
- **Happy Hopper:** no La Vergne or Mt. Juliet directory (404 under both spellings). Lebanon, Antioch and Hermitage list no
  venue with deals. Murfreesboro lists about 170 venues, 16 with deals.
- **Nashville Guru** has no pages for these towns, or for Donelson, Antioch, Hermitage or Old Hickory; one Donelson venue.
- **Local outlets and visitor bureaus:** no happy-hour guide from Rutherford Source, Murfreesboro Post, DNJ, WGNS, Mt. Juliet
  News, Wilson Post, Lebanon Democrat, Hendersonville Standard, Sumner County Source or Main Street Media; Visit Rutherford
  and Sumner Tourism name no happy hours; Wilson County's CVB site wasn't found. The one local guide read (Murfreesboro
  Pulse) is from 2017.
