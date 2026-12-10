# fix40 discovery task line (one Sonnet agent per zone, WebSearch/WebFetch only)

Today is 2026-12-10. You are finding LEADS for a hobby web app that lists happy hours around Nashville, for the
{LABEL} zone: venues whose own address is in {TOWNS_TEXT}, Tennessee. Leads only: a lead is a bar or restaurant
name, its posted address if the page shows one, and the URL where you saw it. Do NOT collect deal text, prices or
times; another agent researches each lead later from the venue's own pages.

## Searches to run (all of them, in this order)
{SEARCHES}

Open the most promising result pages (local round-ups, venue pages, mall or district directories, OpenTable or Yelp
pages that load). If a page times out or refuses twice, note it and move on; never sign in anywhere and never fill a
form. Search snippets may name a venue: take it as a lead with `evidence` saying "search snippet only".

## What counts as a lead
- A bar or restaurant whose own address is in {TOWNS_TEXT}, TN, and that a page or snippet says has a happy hour
  (including reverse or late-night happy hour).
- For the named places ({PLACES}): a restaurant with a full bar or a bar area is a lead even with no happy-hour
  mention; say so in `evidence` ("restaurant with a bar, no happy-hour mention seen").
- Not a lead: a venue in another town (Nashville proper, Murfreesboro, Smyrna, the other zones' towns, or another
  state's town of the same name, e.g. Lebanon OH/MO/NH, Gallatin MO, Hermitage PA, Antioch CA/IL); a coffee shop,
  bakery or dessert shop with no bar; a liquor store; a venue already in the known list (below).

## Dedupe
The known list is {KNOWN}: `leads_file` (this zone's existing leads), `listed_in_zone` (venues already on the app in
this zone) and `set_aside_by_fix38`. A venue is a duplicate only if it is the SAME location (same name and town, or
same street address). A chain's location in another town is not a duplicate, and a chain's location in this zone's
town IS a duplicate of a known lead with that name and town. Put duplicates in `skipped` with `"why": "already known"`.

## Limit
Up to 25 new leads. If you find more, keep the 25 with the strongest evidence (a venue's own page naming a happy hour
first, then a dated 2026 round-up, then a listing, then a snippet, then "restaurant with a bar").

## Output
Write one JSON object with the Write tool to {OUT}, and rewrite it as you go:
```json
{
  "agent": "discovery-{ZONE}",
  "fetched_at": "2026-12-10",
  "searches": [{"query": "...", "useful_results": 0, "note": "what came back"}],
  "pages": [{"url": "...", "title": "...", "date": "YYYY-MM-DD or null", "ok": true, "leads_taken": 0, "note": "..."}],
  "leads": [{"name": "...", "town": "<one of: {TOWN_LIST}>", "address": "<street, town, TN ZIP or null>",
             "site": "<venue's own site or null>", "url": "<page where you saw it>", "evidence": "<one line>"}],
  "skipped": [{"name": "...", "why": "already known | other town | not a bar or restaurant | over the limit"}]
}
```
`town` uses the app's names: {TOWN_NOTE}
No prose outside the JSON file. In your final message, say how many leads you wrote and list their names.
