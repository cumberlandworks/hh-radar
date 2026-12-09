#!/usr/bin/env node
// fix38 C2 (v2.10): the town zones' leads, built the way fix27 C1 / fix33 built theirs: leads only (name, town,
// address, site, the guide pages), no deal text; deduped against every listed venue (inKind and non-inKind);
// zone assigned by address (hood_zone.js townHoodFor on the address's town and ZIP, else the town the page is for).
//   node build_town_leads.js            (run from this folder; reads leads/raw/*.json, writes leads/)
// Inputs: leads/raw/web-<zone>.json and leads/raw/chrome-hh-ot.json (BRIEF-town-leads.md shape), plus the five
// town leads fix33 set aside in refresh-20261102/leads/outer-skipped.json.
// Outputs: leads/leads-<rutherford|wilson|sumner|southeast>.json, leads/listed-overlap.json (leads already on the
// radar), leads/other-town.json, leads/unzoned.json, leads/lead-counts.json; prints the counts by zone and source.
'use strict';
const fs = require('fs');
const path = require('path');
const REPO = path.resolve(__dirname, '..', '..');
const L = require(path.join(REPO, 'logic.js'));
const { townHoodFor, hoodFromText } = require(path.join(REPO, 'data-src', 'hood_zone.js'));

const TOWN_ZONES = ['rutherford', 'wilson', 'sumner', 'southeast'];
const RAW = path.join(__dirname, 'leads', 'raw');
const OUT = path.join(__dirname, 'leads');
const venues = JSON.parse(fs.readFileSync(path.join(REPO, 'venues.json'), 'utf8')).venues;

// 1. read every raw file
const rows = [], pages = [], otherTown = [];
fs.readdirSync(RAW).filter((f) => /\.json$/.test(f)).sort().forEach((f) => {
  const d = JSON.parse(fs.readFileSync(path.join(RAW, f), 'utf8'));
  (d.pages || []).forEach((p) => pages.push(Object.assign({ file: f }, p)));
  (d.leads || []).forEach((l) => rows.push(Object.assign({ file: f }, l)));
  // an agent's "other town" whose town is in the four zones after all (Old Hickory files under Hermitage) is a lead
  (d.other_town || []).forEach((l) => {
    const h = hoodFromText(l.town);
    if (h && TOWN_ZONES.includes(L.zoneOf(h))) rows.push(Object.assign({ file: f, source: l.source || 'other', confirmed: null }, l));
    else otherTown.push(Object.assign({ file: f }, l));
  });
});
const skipped = JSON.parse(fs.readFileSync(path.join(REPO, 'data-src', 'refresh-20261102', 'leads', 'outer-skipped.json'), 'utf8'));
skipped.forEach((l) => rows.push({ file: 'refresh-20261102/leads/outer-skipped.json', name: l.name,
  town: l.outer_city || (l.hood === 'Donelson & Opry Mills' ? 'Donelson' : l.hood), address: l.address || null,
  site: l.site || null, source: /opentable/.test((l.guides[0] || {}).url) ? 'ot' : 'other',
  url: (l.guides[0] || {}).url, confirmed: (l.guides[0] || {}).confirmed || null }));

// 2. place each row: the address's own town/ZIP first, then the town the page is for
function placeRow(r) {
  let city = null, zip = null;
  if (r.address) {
    const m = r.address.match(/,\s*([A-Za-z.' ]+?),?\s*(?:TN|Tennessee)\b\.?\s*(\d{5})?/i);
    if (m) { city = m[1].trim(); zip = m[2] || null; }
    if (!zip) { const z = r.address.match(/\b(37\d{3})\b/); if (z) zip = z[1]; }
  }
  const hood = (city || zip ? townHoodFor({ city: city || '', zip: zip || '' }) : null) ||
    hoodFromText(r.town) || null;
  return { hood, city: city || r.town || null };
}

// 3. merge rows that are the same location (same normalized name and same street, or same name and no street)
const merged = [];
rows.forEach((r) => {
  const n = L.normName(r.name);
  const st = r.address ? L.normStreet(r.address) : '';
  const p = placeRow(r);
  let m = merged.find((x) => x.n === n && x.hood === p.hood && (!st || !x.st || x.st === st));
  if (!m) {
    m = { n, st, hood: p.hood, rec: { name: r.name, neighborhood_text: r.town || null, address: r.address || null,
      guides: [], site: r.site || null, sources: [] } };
    merged.push(m);
  }
  if (!m.rec.address && r.address) { m.rec.address = r.address; m.st = st; }
  if (!m.rec.site && r.site) m.rec.site = r.site;
  if (r.url && !m.rec.guides.some((g) => g.url === r.url)) m.rec.guides.push({ url: r.url, confirmed: r.confirmed || null });
  if (r.source && !m.rec.sources.includes(r.source)) m.rec.sources.push(r.source);
});

// 4. dedupe against everything listed (the merge rule: same normalized name, or same street with a similar name)
function listedMatch(rec) {
  const n = L.normName(rec.name);
  const st = rec.address ? L.normStreet(rec.address) : '';
  // with no street to compare, a same-name venue only counts in the same zone (M.L. Rose in Murfreesboro is not the
  // Melrose one; Jonathan's Grille in Mt. Juliet and Gallatin is not the Franklin one)
  return venues.find((v) => L.normName(v.name) === n && (st ? L.normStreet(v.address) === st || v.zone === L.zoneOf(rec.hood_guess)
    : v.zone === L.zoneOf(rec.hood_guess))) ||
    venues.find((v) => st && L.normStreet(v.address) === st && L.namesSimilar(rec.name, v.name)) || null;
}
const byZone = {}; TOWN_ZONES.forEach((k) => { byZone[k] = []; });
const overlap = [], unzoned = [];
merged.forEach((m) => {
  const zone = m.hood ? L.zoneOf(m.hood) : null;
  const rec = Object.assign({ hood_guess: m.hood, zone }, m.rec);
  const hit = listedMatch(rec);
  if (hit) { overlap.push(Object.assign({ listed_id: hit.id, listed_name: hit.name, listed_inkind: hit.inkind }, rec)); return; }
  if (!zone || !TOWN_ZONES.includes(zone)) {
    if (zone) otherTown.push({ name: rec.name, town: rec.neighborhood_text, zone, url: (rec.guides[0] || {}).url });
    else unzoned.push(Object.assign({ why: rec.neighborhood_text ? 'town not in the four zones' : 'no town given' }, rec));
    return;
  }
  byZone[zone].push(rec);
});
TOWN_ZONES.forEach((k) => byZone[k].sort((a, b) => (a.hood_guess + a.name).localeCompare(b.hood_guess + b.name)));

const dump = (f, o) => fs.writeFileSync(path.join(OUT, f), JSON.stringify(o, null, 1) + '\n');
TOWN_ZONES.forEach((k) => dump('leads-' + k + '.json', byZone[k]));
dump('listed-overlap.json', overlap);
dump('other-town.json', otherTown);
dump('unzoned.json', unzoned);
const perSource = {};
TOWN_ZONES.forEach((k) => {
  perSource[k] = {};
  byZone[k].forEach((r) => r.sources.forEach((s) => { perSource[k][s] = (perSource[k][s] || 0) + 1; }));
});
const perHood = {};
TOWN_ZONES.forEach((k) => byZone[k].forEach((r) => { perHood[r.hood_guess] = (perHood[r.hood_guess] || 0) + 1; }));
const counts = { raw_rows: rows.length, merged_locations: merged.length, per_zone: {}, per_hood: perHood, per_source: perSource,
  listed_overlap: overlap.length, other_town: otherTown.length, unzoned: unzoned.length,
  pages: pages.map((p) => ({ source: p.source, url: p.url, ok: p.ok, leads_taken: p.leads_taken, file: p.file })) };
TOWN_ZONES.forEach((k) => { counts.per_zone[k] = byZone[k].length; });
dump('lead-counts.json', counts);
console.log(JSON.stringify({ raw_rows: counts.raw_rows, merged: counts.merged_locations, per_zone: counts.per_zone,
  per_hood: perHood, per_source: perSource, listed_overlap: overlap.length, other_town: otherTown.length, unzoned: unzoned.length }, null, 1));
TOWN_ZONES.forEach((k) => {
  if (byZone[k].length < 10) console.log('NOTE: ' + k + ' has ' + byZone[k].length + ' leads (< 10)');
  if (byZone[k].length > 80) console.log('NOTE: ' + k + ' has ' + byZone[k].length + ' leads (> 80)');
});
