# fix39 S1 task line (given to each of the 4 Sonnet researchers with BRIEF-v2zone.md, unchanged)

Today is 2026-12-10. Read the brief at
~/Documents/Claude-Other-Projects/hh-radar/refresh-20261102/BRIEF-v2zone.md and follow it exactly. Your
leads are in {LEADS}. Write your one JSON object (the brief's output shape) with the Write tool to {OUT}, and rewrite
it as you go.

This batch is the Murfreesboro & Smyrna zone: venues in Murfreesboro, Smyrna and La Vergne, Tennessee. The brief is
worded for Nashville; for this batch:
- `city` is the venue's own town (Murfreesboro, Smyrna or La Vergne), never "Nashville". `neighborhood` is that town.
- The not_added reason `outside Nashville core zones` means here: the venue's own address is outside Murfreesboro,
  Smyrna and La Vergne (e.g. a lead that turns out to be in Nashville, Antioch, Lebanon or Shelbyville).
- Chains (Buffalo Wild Wings, Red Robin, Chili's, Champy's, BJ's, Firebirds, Miller's Ale House, Bar Louie, Puckett's,
  Party Fowl, Sir Pizza, Toot's and similar) are researched at THIS town's location only, from that location's own
  page (its store or location page with this address). Another town's location, or the Nashville one, is not this
  venue. A chain-wide happy-hour page counts only as brief step 11 says (it names Tennessee or "all locations").
- Most leads have no address: find the venue's own posted address (street, city, 5-digit ZIP) on its own site or
  location page. Never guess coordinates and never return lat/lon.
- A Facebook or Instagram page you can't read without signing in is not a source; say so in research_notes.
