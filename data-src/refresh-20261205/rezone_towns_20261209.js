#!/usr/bin/env node
// fix38 (v2.10): re-zone every venue by address into the town zones (hood_zone.js rezoneHood).
//   node rezone_towns_20261209.js <venues in> <venues out>
// Only `hood`, `zone`, and a `neighborhood` that simply repeated the old hood change; the script refuses to write if
// anything else differs, and validates the result with logic.js. Prints the venue count per zone before and after,
// and every venue whose hood moved.
'use strict';
const fs = require('fs');
const path = require('path');
const REPO = path.resolve(__dirname, '..', '..');
const L = require(path.join(REPO, 'logic.js'));
const { rezoneHood } = require(path.join(REPO, 'data-src', 'hood_zone.js'));

const [src, out] = process.argv.slice(2);
const data = JSON.parse(fs.readFileSync(src, 'utf8'));
const before = JSON.parse(JSON.stringify(data));
const count = (vs) => vs.reduce((m, v) => { m[v.zone] = (m[v.zone] || 0) + 1; return m; }, {});
const moved = [];
data.venues.forEach((v) => {
  const hood = rezoneHood(v);
  const zone = L.zoneOf(hood);
  if (!zone) throw new Error(v.id + ': hood ' + hood + ' has no zone');
  if (hood !== v.hood || zone !== v.zone) moved.push([v.id, v.name, v.hood + ' / ' + v.zone, hood + ' / ' + zone]);
  if (v.neighborhood === v.hood && hood !== v.hood) v.neighborhood = hood;
  v.hood = hood;
  v.zone = zone;
});
// nothing but hood / zone / neighborhood may change
data.venues.forEach((v, i) => {
  const a = Object.assign({}, before.venues[i]), b = Object.assign({}, v);
  ['hood', 'zone', 'neighborhood'].forEach((k) => { delete a[k]; delete b[k]; });
  if (JSON.stringify(a) !== JSON.stringify(b)) throw new Error(v.id + ': a field other than hood/zone changed');
});
if (JSON.stringify(Object.assign({}, before, { venues: [] })) !== JSON.stringify(Object.assign({}, data, { venues: [] }))) {
  throw new Error('a top-level field changed');
}
const errors = L.validateVenues(data);
if (errors.length) { console.error(errors.slice(0, 20).join('\n')); process.exit(1); }
fs.writeFileSync(out, JSON.stringify(data, null, 1));
const zb = count(before.venues), za = count(data.venues);
console.log('zone | before | after');
L.ZONES.map((z) => z.key).concat(Object.keys(zb).filter((k) => !L.zoneOf(L.ZONES.find((z) => z.key === k) ? '' : ''))).forEach((k, i, arr) => {
  if (arr.indexOf(k) !== i) return;
  console.log(k + ' | ' + (zb[k] || 0) + ' | ' + (za[k] || 0));
});
console.log('moved ' + moved.length + ':');
moved.forEach((m) => console.log('  ' + m.join(' | ')));
