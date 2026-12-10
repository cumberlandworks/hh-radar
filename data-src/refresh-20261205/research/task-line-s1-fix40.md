# fix40 S1 task line (given to each of the 4 Sonnet researchers with BRIEF-v2zone.md, unchanged)

The common part is below; {ZONE_PARAGRAPH} is the researcher's own zone, from the three paragraphs at the end.

---
Today is 2026-12-10. Read the brief at
~/Documents/Claude-Other-Projects/hh-radar/refresh-20261102/BRIEF-v2zone.md and follow it exactly. Your
leads are in {LEADS}. Write your one JSON object (the brief's output shape) with the Write tool to {OUT}, and rewrite
it as you go. Use WebSearch and WebFetch only.

{ZONE_PARAGRAPH}

The brief is worded for Nashville; for this batch:
- `city` is the town the venue's own posted address names (see above), never a guess. `neighborhood` is the app's
  town name given above.
- The not_added reason `outside Nashville core zones` means here: the venue's own address is outside this zone's
  towns (e.g. a lead that turns out to be in Nashville proper, Murfreesboro, Goodlettsville, or another zone's town).
- Chains (Buffalo Wild Wings, Red Robin, Chili's, Applebee's, BJ's, P.F. Chang's, The Cheesecake Factory, Saltgrass,
  Brixx, Jonathan's Grille, Cheba Hut, Twin Peaks, Miller's Ale House, Bar Louie, Puckett's and similar) are
  researched at THIS town's location only, from that location's own page (its store or location page with this
  address). Another town's location, or the Nashville one, is not this venue. A chain-wide happy-hour page counts
  only as brief step 11 says (it names Tennessee or "all locations").
- Most leads have no address: find the venue's own posted address (street, city, 5-digit ZIP) on its own site or
  location page. Never guess coordinates and never return lat/lon.
- A Facebook or Instagram page you can't read without signing in is not a source; say so in research_notes.
- A search engine's excerpt of a page that won't load for you is not a source (the runbook's Red Robin rule): if the
  location page itself never loads, say so in research_notes and don't take times from the excerpt.
- A guide article's publish date is not a "confirmed" mark (brief step 3, strict): only a guide that marks the
  entry itself as confirmed/verified/updated in 2026 qualifies.
- When a venue's site links ONE drink or happy-hour menu for every location, it applies to this location too; say
  so in research_notes.
---

## Zone paragraphs

### wilson
This batch is the Mt. Juliet & Lebanon zone: venues whose own address is in Mt. Juliet or Lebanon, Tennessee
(Wilson County). `city` is "Mt. Juliet" or "Lebanon"; `neighborhood` is "Mt. Juliet" or "Lebanon".

### sumner
This batch is the Hendersonville & Gallatin zone: venues whose own address is in Hendersonville or Gallatin,
Tennessee (Sumner County). `city` is "Hendersonville" or "Gallatin"; `neighborhood` is "Hendersonville" or
"Gallatin".

### southeast
This batch is the Antioch, Hermitage & Donelson zone: venues whose own address is in Antioch (incl. Cane Ridge, ZIP
37013), Hermitage or Old Hickory (ZIPs 37076, 37138), or Donelson / Opry Mills / Music Valley / Gaylord Opryland
(ZIP 37214). These are parts of Metro Nashville, so `city` is the city line of the posted address as written there
("Antioch", "Hermitage", "Old Hickory" or "Nashville"), and the ZIP must be the posted one. `neighborhood` is
"Antioch", "Hermitage" (incl. Old Hickory) or "Donelson & Opry Mills" (incl. Music Valley and Opryland). If a
venue's posted address is in Nashville with another ZIP, research it anyway, add it if it qualifies with its posted
address, and say so in research_notes: the executor places it by its address.
