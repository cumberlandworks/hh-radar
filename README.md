# Nashville Happy Hour Radar

Live happy hours across Nashville. inKind restaurants are marked: they give you bonus credit.
https://cumberlandworks.github.io/hh-radar/

Built by TJ White with an AI assistant.

A phone-usable page that answers "it's 7pm — which places near me have a
happy hour now or in the next 2 hours?" Food discounts are the priority; drinks
secondary.

Static site, no backend, no build step: `index.html` + `venues.json` + `logic.js`.
Data is pulled from inKind and researched by hand, then **baked into venues.json and
committed** — the published page never calls inKind or any other site at runtime.
Your phone's clock and GPS are the only inputs; GPS coordinates never leave the device.

One deliberate exception since v1.5: tapping **Send** in the feedback box POSTs your
note to a Google Form (see *Feedback inbox* below). Nothing else on the page ever makes a
network call beyond its own files (the page, `logic.js`, `venues.json`, the icons, and on
desktop the referral QR image).

The update check (v1.22) is the only fetch besides `venues.json` and that feedback POST.
When the page comes back after 15+ minutes hidden, or is restored from the browser's
back/forward cache, it asks for `version.txt` (this site's own file, `cache: 'no-store'`);
if that differs from `APP_VERSION`, a slim bar offers a Refresh. Never on first load, never
polled, silent on any error. `version.txt` must hold the APP_VERSION string; a test fails
if the two differ. The footer's referral, LinkedIn and GitHub links are plain
links: nothing is fetched until the reader taps one.

Coverage (refresh of 2026-10-23, v1.10; hours corrected in v1.11; 615chuTNey dropped as
permanently closed in v1.12; a browser pass of Google business listings and venue sites on
2026-10-25, v1.14; deal text cleaned and two unexplained specials dropped in v1.20; Blue Coast's
Tuesday family night dropped in v1.21): **159** inKind
partners in the Nashville metro per inKind's own map API, every one researched by hand: hours, happy
hour, lunch specials. **140 windows** (99 happy hour, 37 special, 4 lunch). **68** venues have a happy
hour, **85** were checked and have no window at all, and **6** have only a special or lunch window
(measured on the v1.21 data); none is "not checked yet". Hours: 41 venues
carry Google-listing hours and 3 their own site's (v1.14), 109 the 2026-10-23 research, 1
inKind's 2026-09-05 hours; 4 are marked unconfirmed (low confidence) and 5 have none on file.
One venue (Punk Wok) carries a temporary closure.
Since v2.0 the page also lists non-inKind venues, zone by zone: see *v2: all happy hours* below.

## v2: all happy hours (since v2.0, BLOCK-hh-radar-fix27)

TJ, 2026-11-02: "I want to expand the happy hour to be all happy hours in Nashville and be able to select InKind
or all". The page defaults to **All**, with an **inKind only** toggle next to Food-first / Drink-first (saved per
browser as `hhradar-scope`). One function, `L.scopeVenues`, decides the list; the page keeps the file in
`state.allVenues` and every view (NOW and its counts, the Where sheet and zone chips, the map, the Day Grid and
its coverage line, Surprise me, the empty state, the feedback context line) reads the scoped `state.venues`.
inKind cards keep their badge and inKind button; non-inKind cards have neither, and their grid row's K column is
blank. The footer's venue and window counts are the whole file.

**Status** (v2.13, 2026-12-22): **all 11 research zones are done**: the 7 core zones and the four town zones, so the Day
Grid's "so far" line is gone. 180 non-inKind venues with a happy hour sit next to 187 inKind ones (367 venues, 433
windows in all). fix41 re-opened every window's source again two weeks after the December re-check (a 60-window sample
had drifted 13%), ran the closure check on every non-inKind venue, pulled inKind's roster and recorded the holiday
closures and pauses the venues have posted; the "now" columns below are as of v2.13.

**inKind as of v2.13** (roster pulled 2026-12-22): 187 partners in the metro (one closed for good, 8 joined, one of them
already listed as a non-inKind venue). **133 windows** (101 happy hour, 28 special, 4 lunch). **70** have a happy hour
and **110** have no window at all.

| Zone run | Block run | Added in the run | Non-inKind in the zone now | Their happy-hour windows |
|---|---|---|---|---|
| Downtown | fix27 (v2.0); Rare Bird addendum in fix28 | 25 + 1 | 22 | 28 |
| Gulch & Midtown | fix28 (v2.1) | 32 | 35 | 53 |
| East | fix29 (v2.2) | 19 | 13 | 22 |
| Germantown & North | fix30 (v2.3) | 14 | 16 | 22 |
| South | fix31 (v2.4) | 20 | 20 | 24 |
| West | fix32 (v2.5) | 11 | 10 | 13 |
| Franklin & Brentwood | fix33 (v2.6) | 33 | 32 | 38 |
| Murfreesboro & Smyrna | fix39 (v2.11); 2 more in the fix40 addendum (v2.12.1) | 15 + 2 | 17 | 25 |
| Mt. Juliet & Lebanon | fix40 (v2.12) | 3 | 3 | 6 |
| Hendersonville & Gallatin | fix40 (v2.12) | 5 | 5 | 11 |
| Antioch, Hermitage & Donelson | fix40 (v2.12); 1 more in fix41 (v2.13) | 6 + 1 | 7 | 8 |

"Added in the run" is each zone file's own count (`not-added-<zone>.md`, first line); "now" counts venues by the
zone their own point puts them in, so a venue a run added but placed in a neighbouring zone (AVO, West → Gulch;
Folk, Plane Jane and others, East → North) counts there. The one later removal is The GreenHouse Bar (South,
fix32: all-day menu, no happy hour). Franklin's leads came from Franklin & Brentwood guides, not the five
Nashville ones (`leads/raw/franklin/fetch-log-franklin.md`).

**Scope.** 11 research zones (v2.10): the 7 core zones (Downtown, Gulch & Midtown, Germantown & North, East, South,
West, Franklin & Brentwood) and the four town zones around Nashville (fix38, TJ's "The ring around Nashville"):

| Zone key | Label | Hoods | Hue |
|---|---|---|---|
| `rutherford` | Murfreesboro & Smyrna | Murfreesboro, Smyrna, La Vergne | 11 |
| `wilson` | Mt. Juliet & Lebanon | Mt. Juliet, Lebanon | 170 |
| `sumner` | Hendersonville & Gallatin | Hendersonville, Gallatin | 315 |
| `southeast` | Antioch, Hermitage & Donelson | Antioch, Hermitage, Donelson & Opry Mills | 220 |

They show like Franklin & Brentwood: label rows under the map (the map stays the core schematic), rows in the Where
sheet, chips on desktop. Every venue is placed by its own address (`data-src/hood_zone.js` `rezoneHood`: the town the
address names, then the Antioch/Hermitage/Donelson ZIPs; Old Hickory files under Hermitage). Murfreesboro & Smyrna
was researched in fix39 (its files: `data-src/refresh-20261205/venues-20261210-08-rutherford.json`,
`not-added-rutherford.md`, `research/rutherford/`). The other three ran together in fix40
(`venues-20261210-09-wilson.json`, `-10-sumner.json`, `-11-southeast.json`, a `not-added-<zone>.md` each, and
`research/fix40/` with `research/<zone>/`). Hermitage got its first in fix41 (Pooky Jane's); Lebanon and Antioch still have
none: every lead there was "no happy hour found" or closed.
Outer suburbs (Dickson, Lewisburg) stays inKind only.

**Schema additions** (`schema_version` stays 2; the file is a superset):
- A non-inKind venue has `"inkind": false`, an id `nv-<slug>` (the lowercased name plus the street number, e.g.
  `nv-pinewood-social-33`; `L.nvIdFor`), no `inkind_id` / `inkind_url`, a required `official_site`, and
  `status`, `hours`, `hours_confidence`, `hours_source`, `hood`, `zone`, `lat`, `lon`, `address`, `zip` as for
  inKind venues. It is added only with at least one `happy_hour` window, so `verified_no_hh` is always false.
- Its windows' sources are typed: `{ "url", "kind": "venue" | "social" | "guide", "seen": "YYYY-MM-DD",
  "confirmed": "YYYY-MM-DD" | null }` (`confirmed` is a guide's own "confirmed" date). inKind venues keep plain
  URL strings; `L.sourceUrl` reads both.
- `coverage` is `{ "text", "v2_zones_done": [zone keys] }` (a string before v2.0). While some research zones are
  not done, the Day Grid's coverage line says "Every happy hour so far: <zones>. Other areas show inKind restaurants
  for now." (All only); it disappears once all 11 are listed (v2.10; it was 7, so the line is back).
- `hours_source` may be `Google listing YYYY-MM-DD` (hours read off the Google listing, confidence med).

**The trust bar** (`validate.js` enforces it on every `inkind: false` happy_hour window). A venue is listed only
if the venue's own site, menu or socials show the happy hour, or a guide entry the guide itself confirmed in
2026 does. Guides are leads only. Deals come from a venue or social source, or the window's `notes` say they came
from a 2026-confirmed guide entry ("Deals as listed by <guide>, confirmed YYYY-MM-DD. Check with the venue.").
`nv-` ids are unique, and no `nv-` venue may duplicate an `ik-` venue (the same normalized name within 0.15 mi,
or the same street address with a similar name, since v2.0.1). Anything weaker is left out and listed in the zone's not-added file.

**How a zone run works** (`BLOCK-hh-radar-v2zone-20261102.md`, one per zone after Downtown):
1. Leads: `refresh-20261102/leads/leads-<zone>.json`, built once by `build_leads.js` from five guides (Nashville
   Guru's day pages, NashvilleGo, The Infatuation, StyleBlueprint, NASHtoday): names, neighborhoods, guide URLs
   and confirmed dates only, deduped against the inKind venues (`inkind-overlap.json`; `inkind-crosscheck.md`
   lists inKind venues marked no-happy-hour that a guide lists).
2. Research: up to 4 subagents, each with `BRIEF-v2zone.md` unchanged, return `{added, not_added}`.
3. Hours gaps: the Google listing, read in a browser (cap 30).
4. Geocode: `geocode_v2zone.py` (Nominatim, 1 request/s, User-Agent `hh-radar-build/2.0`); a point whose zone
   differs from its address's neighborhood is listed and settled by hand. Coordinates are never guessed.
5. Merge: `merge_v2zone.py <venues.json> <zone> <research JSON>` assigns ids, hood and zone, dedupes against the
   whole file, validates, writes `venues-v2-<NN>-<zone>.json` and `not-added-<zone>.md`, and appends the zone to
   `coverage.v2_zones_done`.
6. Spot check: 10 random new windows re-opened at their source (days, times, two prices each); below 9 of 10,
   fix and re-check another 10. Then the venues file is installed as `venues.json`, byte for byte.

**File chain.** `data-src/refresh-20261023/venues-20261025o.json` (v1.24) →
`data-src/refresh-20261102/venues-v2-01-downtown.json` (v2.0) → `venues-v2-01-downtown-b.json` (v2.0.1) → `venues-v2-02-gulch.json` → … →
`venues-v2-07-franklin.json`. Each is the one before plus one zone. The scripts (`build_leads.js`,
`v2zone_helper.js`, `geocode_v2zone.py`, `merge_v2zone.py`), the brief, the leads and each zone's research JSON
and not-added file sit beside them. The hood rules they share live in `data-src/hood_zone.js` (split out of
`assign_hood_zone.js`).

## Files

- `index.html` — the app (NOW view + DAY GRID), inline CSS + UI/rendering JS.
- `logic.js` — pure date/window-resolution + schema-validation functions, shared by
  `index.html`, `validate.js`, and `tests/windows.test.js` (one source of truth).
- `venues.json` — the data. Don't hand-edit; fix via `data-src/` + regenerate, or a
  documented manual edit noted in `CHANGELOG.md`.
- `validate.js` — Node schema/semantic validator (`node validate.js venues.json`).
- `tests/windows.test.js` — `node --test` suite for the window-resolution logic.
- `manifest.json`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` — PWA install.
- `sitemap.xml`, `<key>.txt` — for search engines (see *Search*).
- `og-preview.png` — the 1200x627 link-preview image (Open Graph / LinkedIn), a real
  screenshot of the NOW view taken with `?now=2026-10-27T17:30` (re-taken in v1.20 for the new subtitle and card
  lines, and in v1.21 for the Blue Coast removal: light theme, storage cleared, referral bar dismissed, the v1.12 framing;
  re-taken from the live v2.6 site, all 7 zones: Live now 192; last re-taken in v2.9 from the local v2.9 preview: Live
  now 188).
- `inkind-referral-qr.svg` — the QR for the inKind referral link, shown on desktop only.
- `data-src/` — provenance: per-batch research JSON and the generator scripts. The raw inKind
  pulls are not published (removed 2026-10-29), so the scripts that read them need a fresh pull to re-run. Read-only history, not used at runtime. `data-src/refresh-20261023/`
  is the worked example of a full refresh (see *Refresh runbook*).

## Search (v2.8)

- **Property:** Google Search Console, URL prefix `https://cumberlandworks.github.io/hh-radar/`. Bing Webmaster Tools imports
  it from there; that step needs TJ's sign-in (see the fix36 report in the thread folder).
  The verification tag in `index.html` has to stay, or Google drops the verification.
- **Sitemap:** `sitemap.xml`, one URL, `<lastmod>` = `generated` in `venues.json`. A test fails if they differ.
- **robots.txt:** a project site can't have one, so it's in the separate repo `cumberlandworks/cumberlandworks.github.io`,
  which also redirects the bare domain here.
- **Each data release:** after it's live, send one IndexNow ping (the key file is at the repo root):

  ```bash
  curl -s -o /dev/null -w '%{http_code}\n' 'https://api.indexnow.org/indexnow?url=https://cumberlandworks.github.io/hh-radar/&key=ce1611832e744a62c9a730ca663c9e3b&keyLocation=https://cumberlandworks.github.io/hh-radar/ce1611832e744a62c9a730ca663c9e3b.txt'
  ```

## Tip link (v1.10, set in v1.13)

`index.html` carries one constant, `TIP_URL`, next to `APP_VERSION`. Since v1.13 it is set
to TJ's Venmo, `https://venmo.com/u/Tjwhite-` (TJ's call, 2026-10-23). The card it draws (`tipSectionHtml` in logic.js) sits between the
referral and Feedback in the referral's style: "Enjoying the radar?" (v1.14; "Like the
radar?" before) / "Tip on Venmo:
@Tjwhite-", the handle being the url's last path segment, linked in a new tab with
`rel="noopener"`. Since v1.17 it has no QR on any platform (TJ, 2026-10-25: "one QR code -
dont hide"); the referral card's is the page's only one. Set `TIP_URL = ''` and nothing
renders and nothing is in the DOM.

## Referral bar and card (v1.10, bar v1.14, in-place offer v2.7)

The inKind referral card ("New to inKind?") sits between Settings and the tip card. Since
v1.14 it is tinted with the amber tokens in both themes and its link is a "Get $25 off"
button (new tab, `rel="noopener"`); desktop keeps the QR beside it, captioned "Scan for $25
off" since v1.17. A thin bar above the header ("New to inKind? $25 off your first $50+ meal ·
I get a credit too") says the disclosure itself. Since v2.7 tapping it opens a small panel
under the bar with the button and "Terms apply", so the page doesn't move. Its × (aria-label
"Dismiss") hides it and writes `hhradar-refbar-dismissed`, and so does taking the offer. When
storage is blocked the bar simply shows again next visit (`refBarDismissed` / `dismissRefBar`
in logic.js). No referral card, no bar.

## Feedback inbox (v1.5, rewritten for strangers in v1.6)

The page's "Feedback" box (bottom of the page, plus a link in the header) is a published
Google Form used as a dumb inbox. Anyone can send a note — no Google account, no GitHub
account, no sign-in of any kind. Notes are held in `localStorage` until the user taps
**Send**, which POSTs each one to the Form's `formResponse` endpoint with
`fetch(url, { method: 'POST', mode: 'no-cors', body: FormData })`.

v1.6 rewrote the box for a reader who has never heard of this project: **Send** is the one
obvious action (it adds whatever is typed and then sends, so there is no separate "add"
step), **Save for later** is the secondary, and "Prefer a form? Open it" is a text link
rather than a third button. The v1.5 "me / someone told me" toggle is gone — it encoded the
maintainer's relay case and meant nothing to anyone else — and with it the `relayed:` flag
on the context line. Three optional chips (👍 Liked it · 💡 Idea · 🐛 Problem) prefix the
note with `[liked]` / `[idea]` / `[problem]` so the inbox sorts itself; the tagging rule is
`composeNote()` in `logic.js`, which is where the tests can reach it.

- Form (public, no sign-in, no email collection):
  `https://docs.google.com/forms/d/e/1FAIpQLSd8agMFwn3sKsTHR3q5jn9oUyn72UTeHBBZDFWd9zmTlBe83Q/viewform`
- Fields, hard-coded in `index.html`: `entry.1197018871` Note · `entry.1201373577` From ·
  `entry.432176984` Context. **These ids change if the Form is edited** — re-read them from
  the live viewform's `FB_PUBLIC_LOAD_DATA_` after any edit, or Send quietly stops landing
  rows (the `no-cors` response is opaque, so the page cannot detect the failure — which is
  also why "Sent — thank you." is a statement about the request leaving the device, not
  about Google accepting it).
- Responses land in a private Google Sheet that only TJ can open.
  Its columns are Timestamp · Note · From · Context.
  **The Sheet's Timestamp column is UTC, not Central** — it reads about five hours ahead of
  the note's own clock. Every note's Context line carries the local time it was written
  (`... · noted YYYY-MM-DD HH:MM local`), so use that when the two disagree. Code cannot
  change a Sheet's time zone; the fix is manual and belongs to the Sheet's owner:
  File → Settings → Time zone → (GMT-06:00) Central Time → Save.
  The Sheet stays **private — no link-sharing**. The read path is the Drive connector, from
  the thinking thread; there is deliberately no CSV-export tooling in this repo. A Code
  session that needs the notes gets them pasted in.
- Each note carries an auto-generated context line: app version, view (NOW, or GRID + day),
  zone filter, sort, Food/Drink mode, any `?now=` override, the last card the user expanded,
  viewport width, standalone (home-screen) yes/no and a coarse browser family. **Never a
  location** — `state.geo` is not read by the feedback code at all. The box says all of this
  in plain words under "What gets sent with a note", and shows the live line underneath it.

## Schema (v2, since v1.10)

```
file: { schema_version: 2, generated: "YYYY-MM-DD", generator: str, coverage: str, venues: [venue] }
venue: {
  id: "ik-<int>", inkind_id: int, name: str, city: str, neighborhood: str, address: str, zip: str,
  lat: number, lon: number, tz: "America/Chicago",
  inkind: true, inkind_url: url, official_site: url|null, status: "open",
  inkind_app_only?: true,                              // optional (v2.7.1); roster link has no venue page: no button,
                                                       // the card says "Pay with inKind in the app."
  hours: { MON..SUN?: [[ "HH:MM","HH:MM" ], ...] },   // days absent = closed that day; {} = none on file
  hours_source: str,                                   // where the hours came from, and when (see below)
  hours_confidence?: "high"|"med"|"low",               // optional (v2); "low" shows as "unconfirmed"
  hours_notes?: str,                                   // optional (v2); research notes on the hours
  lunch_checked?: bool,                                // optional (v2); lunch specials were looked for
  temp_closed?: [ { from: "YYYY-MM-DD", to?: "YYYY-MM-DD", note: str, source: url, seen?: "YYYY-MM-DD" } ],
                                                       // optional (v1.12); both dates inclusive, from <= to.
                                                       // No `to` = open-ended (v2.7), and `seen` is then required
  windows: [window],
  verified_no_hh: bool, checked: "YYYY-MM-DD", disagreements: [str], notes: str }
window: {
  days: ["MON".."SUN"] (non-empty, unique, in week order),
  start: "HH:MM", end: "HH:MM" | "close",
  area: str|null, kind: "happy_hour" | "special" | "lunch",
  deals: [ { type: "food"|"drink", desc: str, price: str|null } ],   // may be []
  sources: [url] (non-empty), last_verified: "YYYY-MM-DD"|null,
  corroborated: bool, confidence: "high"|"med"|"low", notes: str,
  research_notes?: str,                                // optional (v1.12); see Semantics
  verify_reason?: str,                                 // optional (v2.7); the "Verify" line, reader text
  posted_week?: { from: "YYYY-MM-DD", to: "YYYY-MM-DD" },   // optional (v2.7); a week-specific post
  paused?: [ { date: "YYYY-MM-DD", source: url, note?: str } ] }  // optional (v2.13); dates this window does not run,
                                                       // unique; the venue is open (closed = temp_closed)
```

What changed from v1 (the validator, `validateVenues` in `logic.js`, enforces exactly this):

1. `schema_version` must be **2**.
2. `verified_no_hh` no longer has to equal `windows.length === 0`. The only error is
   `verified_no_hh: true` on a venue that has a `kind: "happy_hour"` window. So:
   `windows: []` + `verified_no_hh: true` = checked, no happy hour;
   `windows: []` + `verified_no_hh: false` = **happy hour not checked yet**;
   a venue with only a lunch or special window can be verified no-HH.
3. `kind` may also be `"lunch"`.

The optional venue fields (and, since v1.12, `temp_closed` and the window's
`research_notes`) are type-checked when present and fine when absent; the schema version
stays 2.
`hours_source` now names where the hours came from: the 2026-10-23 refresh writes
`researched YYYY-MM-DD (high|med|low confidence): <url> [<url>]`, `inKind map API
YYYY-MM-DD (...)` for the 11 venues that kept inKind's older hours, or `none found
YYYY-MM-DD`. (In v1 the hours always came from inKind; inKind stopped publishing them.)

## Semantics

- `days` = the calendar day the window STARTS, in venue tz (all v1 venues are
  `America/Chicago` — the app asserts this at load and shows an error banner rather
  than guessing if it's ever untrue).
- A window is ACTIVE at instant t if, for some day D in `days`, t ∈ [D start, D end).
  If `end <= start` (e.g. 22:00→02:00) the end is on D+1.
- `end: "close"` resolves to the LAST closing time in `hours[D]`; if that closing time
  is `<=` the window start (e.g. "00:00", "03:00") it is on D+1. If `hours[D]` is
  missing, the window is treated as ending at 23:59 on D, and its card says "Closing time
  isn't posted" (v1.24, `L.hoursCaveat`).
- STARTING SOON = not active now and the window's next start is within 120 minutes.
- STALE = `last_verified` null OR older than 60 days from the phone clock's date.
  UNVERIFIED = `confidence == "low"`. Both render as a badge; neither hides a venue.
- FOOD-FIRST is render-time: a window "has food" iff any deal has `type: "food"`.
  Nothing is dimmed (v1.22): a card whose window has deals but none of the chosen type
  carries a "Drinks only" (Food-first) or "Food only" (Drink-first) badge
  (`L.onlyBadgeFor`), and a window with `deals: []` says "Deals not posted, ask at the
  bar". In the Day Grid a happy hour with the chosen type is filled (amber, or solid drink
  blue in Drink-first), one with only the other type is an outline, and one with no deals is
  a grey outline (`L.gridBlockLook`). Nothing is ever filtered out at the data level.
- `kind: "special"` windows render in the NOW view with a small "special" tag and in
  the DAY GRID with a hatched block. They count toward "live now".
- `kind: "lunch"` (v1.10) is handled exactly like `special` (NOW lists, counts, food-first
  ranking, grid rows; like specials it is not in the Surprise me pools, which promise a
  happy hour) except: its tag reads "lunch", its grid block is a dotted green block of its
  own, and it is never "all-day" (`isAllDay` stays gated on `special`).
- **All-day** (`isAllDay`): a `special` whose resolved span on a day it runs is 5 hours or
  more. v1.13 dropped the old "starts before 2pm" rule, so a short morning special (The
  Loading Dock, 7–9am) is a normal block that can start soon. Since v1.24 an all-day window is
  filed like any other in NOW (live -> "Live now", within 2 hours -> "Starting soon"; there is no
  "All-day specials" section) and its window line reads "All-day special · …".
- **One live count** (v1.24, `L.nowEntries`). The "Live now (N)" heading, the phone Where
  sheet's "Show N live now" and the zone chips' NOW numbers (`L.liveCountsByHood`) all count the
  same entries: one per live window (a card), not per venue. Inside each NOW section happy hours
  come first, then a thin "Lunch & specials" label over the rest.
- **"Not checked yet" is never "no happy hour"** (v1.10). Anything that counts verified
  no-HH venues counts only `windows: []` + `verified_no_hh: true`. The Day Grid footer
  lists the others separately as "N not checked yet", each reading "Happy hour not
  confirmed yet".
- **Venue hours on every card** (v1.10, `hoursStatus` in logic.js): "Open · closes 9pm",
  "Closed 2:30–5pm · reopens 5pm" (closed now between two of today's ranges), "Opens 5pm",
  "Closed today", "Closed for the day", or "No hours on file". A range whose close is
  `<=` its open ends on D+1, the same rule as `end: "close"`, so a range that started
  yesterday and runs past midnight reads as open now. Ranges that touch are one stretch.
  The expanded card shows the whole week (`weekHours`; a split day is two ranges) and one
  line saying where the hours came from and the date, plus "unconfirmed" when
  `hours_confidence` is `"low"`. The hours line is about the clock, never a filter:
  a happy hour on a day the hours say closed still shows, with "Verify before you go" and a
  plain sentence (below).
- A window on a day the venue's own `hours` say it's closed is still evaluated (the
  window data wins) but is never silently dropped. Since v1.24 (`L.hoursCaveat`) the card
  carries "Verify before you go" and one sentence in the body ink: "Heads up: posted hours say
  closed on Mon. Call ahead." No hours on file reads "We don't have this venue's hours. Call
  ahead." There are no red badges.
- **Open hours on the Day Grid** (v1.11, `openBands` in logic.js): every row carries a
  quiet grey band behind its deal blocks for the venue's open ranges that day (built from
  the same merged ranges as `hoursStatus`), so open, close and a closed gap between lunch
  and dinner read at a glance. A range past midnight runs to its real close; bands clip to
  the grid's axis (11am–2am, or earlier for a morning deal since v1.12). `hours_confidence: "low"` bands are fainter with a dashed edge;
  no hours on file = no band. Blocks always sit on top, including any that fall outside
  the band.
- **Temporary closures** (v1.12, `temp_closed`). When today's date (America/Chicago) is inside
  a range, the card's hours line reads "Closed until Thu, Oct 29" (the day after `to`) plus
  the range's note, and wins over every other hours state. The venue's windows on those dates
  are not live, not starting soon, not on the map's live dots and not in either Surprise me
  pool, and its Day Grid row for such a date shows a plain "Closed (temporary)" label instead
  of bands and blocks. A grid weekday stands for its next date (today or later). The windows
  stay in the data. A range in the past never matches. With no posted reopening date (v2.7),
  `to` is left out and the hours line reads "Temporarily closed", with no date. Since v2.7 the
  grid note's count and the Where button leave a venue out on its closed dates.
- **Paused dates** (v2.13, the window's `paused`). The venue is open that date but this window does not run (a posted
  early close, "no specials on holidays"). On that date the window is not live, not starting soon, not on the map and not
  in Surprise me, exactly like a closed date but for one window; a Day Grid row with nothing left says "No happy hour
  this date". The card names coming closures and pauses in one line ("Closed Dec 25", "No happy hour Dec 24"); past
  dates never show. A posted early close pauses a window when it leaves half or less of it.
- **Holiday note** (v2.13, `holidayNote`). From 2026-12-23 through 2027-01-02 on the page's clock, NOW and the Day Grid
  open with "Holiday weeks: many happy hours pause Dec 24–25 and Dec 31–Jan 1. Check before you go." It turns itself off;
  change the dates in `HOLIDAY_NOTE` (`logic.js`) for the next holiday.
- **Outside posted hours** (v1.12, `outsideHoursDays`). A window interval on a day the venue
  IS open that is not wholly inside one of the merged open stretches `hoursStatus` uses
  (early start, a deal in a lunch–dinner gap, a close after the venue's) is never hidden.
  Since v1.24 its card has "Verify before you go" and a sentence: "Heads up: posted hours on
  Mon are 11am–4:30pm, which don't cover this happy hour. Call ahead." Days with the same hours
  are grouped (`formatDays`); past two different groups it says "on Tue–Fri don't fully cover
  this happy hour".
- **Morning deals on the Day Grid** (v1.12, `gridAxisStart`). The axis starts at 11am unless
  a shown row has a window drawn as a normal block (v1.13 `gridBlockStarts`: not an all-day
  bar) starting earlier on the selected day; then it starts at that hour
  (rounded down, never before 6am). Bands, blocks, hour lines and the now line follow it. A
  phone labels every 2nd hour, every 3rd once the axis runs past 15 hours. Rows for a
  temporarily closed date do not move the axis.
- **Deal lines** (v1.12, `dealPriceLabel`): text, then the price as its own muted token, no
  dash. The price is left out when the text already says it (every number in it appears in
  the text; or, for a wordy price like "half price", the price itself does, ignoring case and
  spacing). A leading minus reads as a discount: "-$2" -> "$2 off".
- **Window lines** (v1.20 C2, `L.windowLine`). Every card, in every view, prints each deal
  window's kind, days, times and area on one line directly above that window's deals, in the
  deal text's colour and weight: "Happy hour · Mon–Fri 4–6pm · bar only", "Lunch special ·
  Tue–Fri 11am–2pm · dine-in only", "Special · Tue 5–8:30pm". It is the only place a card
  says when (the old green lunch line and grey schedule line are gone). Day lists read as
  ranges (`formatDays`: "Mon–Sat", "Mon, Wed–Fri", "Daily"; a pair stays "Sat, Sun").
- **"close"** (v1.20 C3, `L.windowTimeLabel`). A window that ends at "close" prints the venue's
  real close for its days ("5–8:30pm", "9pm–2am"); when its days close at different times, or no
  hours are on file, it says "11am until close" and never invents one. The Day Grid card, its
  block labels and the "other days" list use the same rule for their one day.
- **Day Grid card** (v1.20 C4). It describes the selected day: "Tue: open 11am–9pm" (or "Tue:
  closed"), not the live clock. Only NOW shows "Open · closes 9pm". Since v1.24 nothing a
  reader sees is red except the debug-position line; "Closed" is bold body ink.
- **Source notes** (v1.20 C8, `L.sourceNoteLines`). The expanded card's "Source notes" shows one
  sentence built from the data: "Checked on <first source's host> · <last_verified>", plus
  "Sources disagree — check before you go" when the venue has `disagreements`. The research prose
  (`notes`, `research_notes`, `disagreements`) stays in the data and is not rendered. A window with
  `research_notes` still shows its reader-facing `notes` as a quiet line under the deals.
- **Badges** (v1.20 C9). inKind, Special, Lunch, Verify before you go (low confidence or not
  checked in 60 days, or, since v1.24, posted hours that don't match the deal; this replaced
  Unverified and the red hours warnings). Each explains itself
  on hover or focus, and a one-line key sits under the NOW list and the Day Grid. "Deal info"
  (was "HH info") opens the window's best source.
- **Day Grid marks** (v1.20 C5/C6). A block prints its times inside it ("4:30–6:30") when they fit,
  otherwise nothing; every day's blocks look alike (only today has the now line). The legend under
  the grid names every mark with the grid's own swatches.
- **Location** (v1.20 C7). With no position, Drive / Walk and the Distance sort say "needs location"
  and are not shown as selected; choosing one shows the "Ask again" prompt, and the choice applies
  as soon as a position arrives.
- Debug override: `?now=YYYY-MM-DDTHH:MM` in the URL forces the clock to that literal
  America/Chicago wall-clock time. Ignored unless the param is present.
- Debug override: `?pos=LAT,LON` forces the reader's position to that point (v1.8), so a
  drive-time verdict can be checked from a known corner of the map without standing there.
  Same contract as `?now`: ignored unless present, **never written to localStorage**, never
  sent anywhere, and it blocks the real Geolocation API from overwriting it for that page
  view. The NOW view prints a red "debug position … — not your real location" line whenever
  it is in force, so a screenshot can never be mistaken for a real one.
- Drive time is a **straight-line estimate computed on the phone** (v1.8; v1.23 numbers):
  crow-flight miles x 1.35 for urban detour, then 20/26/35 mph by distance band, plus one
  minute to pull out. That is drive time only, the number a maps app shows. The arrival
  clock and the "you'd make it" verdict add five minutes to park and walk in. No routing API, no backend, no position leaving the device —
  which is exactly why every line reads "≈" and why the address on a card is a link into the
  reader's own maps app, where the real ETA lives. Walk mode is 3 mph over a 1.25 detour.
  The band table is floored so the estimate can never *fall* as the distance grows (see
  `driveEstimateMin` in logic.js).
- The address on a card opens a maps app — chosen once per phone. The first tap on any
  Directions control asks; the answer is stored in `hhradar-navapp` and changed later under
  Settings at the foot of the page. Before a choice is made it points at Apple Maps on Apple
  platforms and Google Maps elsewhere. The options are per-platform (v1.9): Android offers
  Waze / Google Maps / Default maps app, iOS offers Waze / Apple Maps / Google Maps, and a
  desktop browser offers Apple Maps / Google Maps / Waze web.
- **The Directions control launches the app directly, never through its web page (v1.9).**
  On a phone it is a `<button>` with no `href` and no `target`, and the tap calls
  `location.assign()` on an Android `intent://` url or an iOS `scheme://` url from the same
  page. This is not a style preference: an `https://waze.com/ul` "universal link" is a web
  page first and a hand-off second, so v1.8 opened a tab, loaded waze.com, then switched to
  the app — and backing out of that tab closed it and dropped the reader out of the radar.
  An intent that resolves brings the app forward *without unloading the page*, so the radar
  is still there, same scroll, same open card, on return. Android `intent://` carries its own
  `S.browser_fallback_url`; `geo:` and the iOS schemes do not and fail silently, so those arm
  a 1.2s timer (`NAV_FALLBACK_MS`) that offers a "Didn't open? Open in browser ↗" line if the
  page is still visible — i.e. if nothing ever came forward. Desktop keeps a plain `<a>`,
  because there is no app to launch.

## Refresh runbook (rewritten in v1.10 from what worked on 2026-10-23)

Worked example: `data-src/refresh-20261023/` (the research brief, the four
research batches, the merge script, the hood script and the merge report).

1. In a real browser tab **on `app.inkind.com` itself** (cross-origin fetches are blocked,
   so this runs same-origin from a real tab, never from the published page), make one
   same-origin `GET /api/v5/map`. A pull returning **0 locations is a FETCH BREAK**, not a
   market exit: stop, and never write an empty roster over a good one.
2. In that page, build the TN rows as tab-separated text (fields `location_id`, `name`, `city`,
   `zip_code`, `address`, `latitude`, `longitude`, `timezone`, `status`, `brand_id`, `brand_slug`,
   `purchase_page_link`, `venue_style`; `zip` now comes from `location.zip_code`; the 2026-10-23
   pull itself is not published), take its SHA-256, put the text in the page body, read it back as
   page text, write the file, and compare the hashes. The browser tool truncates script
   return values and blocks base64, and page text turns tabs into spaces, so mark the tabs
   with a placeholder first and restore them after.
3. Diff ids against `venues.json` (new / gone / unchanged). inKind no longer publishes
   hours or happy-hour flags (2026-10-23: `operating_hours`, `happy_hour`, `lunch` and every
   meal flag absent from all 10,975 rows), so inKind is the **roster only** and EVERY venue
   is researched: follow `data-src/refresh-20261023/BRIEF-v2.md`.
4. Merge with the merge script (`merge_20261023.py` is the model), then give each new venue
   its hood **by hand from its street address** (v1.16: `post_20261025l.py` is the model —
   one of the 36 keys in `logic.js` `ZONES`, with `zone` = `zoneOf(hood)`). The hood script
   (`hood_new_20261023.js`, `nearestNeighborhood` + `zoneOf`) is only a fallback for a venue
   nobody has placed yet: nearest-centroid misfiled 7 of the core venues before v1.16, so
   check what it picks against the address. A new hood key needs a `ZONES` entry and a
   `NEIGHBORHOOD_CENTROIDS` entry. Then `node validate.js venues.json` and
   `node --test`. Data-coupled tests (map containment, coverage counts) will name anything
   the new roster moved; a dot that falls outside its own zone's drawn polygon goes in the
   named `MAP_SEAM_EXCEPTIONS` list in `tests/windows.test.js`, with a reason, rather than a
   redrawn polygon. A hood chip only appears once one of its venues has a happy hour
   (computed at load); there is no list of hidden hoods to maintain.
5. Cadence: monthly. fix41 (2026-12-22) is the newest worked example of a re-check: `data-src/refresh-20261222/`, whose
   `build_chain.sh` rebuilds venues.json from the research files in one command. It starts with a seeded 60-window sample
   and widens to every window when 7 or more drifted. fix37 (`data-src/refresh-20261205/`) has the original briefs. Next
   due around **2027-01-22**, or in the first days of January for the menus that turn over at New Year (see the
   watchlist). Still by hand; automate nothing yet.

## Development

```
node validate.js venues.json            # schema/semantic check, exits non-zero on failure
node validate.js venues.json --strict   # same, but also fails on lint warnings (see below)
node --test                             # window-resolution logic tests
python3 -m http.server 8000              # serve locally, then open http://localhost:8000/
```

`validate.js` also runs a WARN-level lint over every `deal.desc` (research prose or
source-hedging language leaking into menu text, an overlong parenthetical, or a
description over 140 chars) and, since v1.11, a closed-day lint ("<venue>: <kind> window on
<D> but hours say closed"; plus "hours may be incomplete" when the hours cover 2 or fewer
days and a window falls on another), since v1.12 an outside-hours lint ("<venue>: <kind>
window HH:MM–HH:MM outside posted hours on <days>", the same rule as the card's sentence), and
prints hits without failing the build — pass
`--strict` to make lint hits fail too. A hit isn't automatically wrong: most are
legitimately long menu-item descriptions (an ingredient list in parentheses); only
rewrite ones that are actually reviewer commentary (moving it to the window's
`notes` field instead).
