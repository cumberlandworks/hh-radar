#!/usr/bin/env python3
"""fix37 C1: diff an inKind TN roster pull against the radar's `ik-` venues.

Usage: python3 diff_roster.py <venues file> <roster TSV> <out JSON>

The TSV is the Chrome agent's pull (header line, a `#` comment line, then one TN row per line). It stays in
the thread folder (never committed); the diff it produces holds no more than the radar already publishes
(name, address, link, status) plus the new rows' ids, so it may live in the repo.

Metro = the October merge's 13 cities (merge_20261023.py METRO) plus the ring towns TJ picked for fix38 that
inKind spells as their own city (La Vergne, Lebanon, Hermitage, Old Hickory, Donelson). Rows elsewhere in TN
are counted by city, for the record.
"""
import collections, json, sys

METRO_OCT = {"Nashville", "Franklin", "Murfreesboro", "Smyrna", "Brentwood", "Mt. Juliet", "Hendersonville",
             "Gallatin", "Antioch", "Spring Hill", "Dickson", "Lewisburg", "Nolensville"}
RING = {"La Vergne", "LaVergne", "Lebanon", "Hermitage", "Old Hickory", "Donelson", "Mount Juliet"}
METRO = METRO_OCT | RING


def read_tsv(path):
    lines = [l.rstrip('\n') for l in open(path, encoding='utf-8')]
    hdr = lines[0].split('\t')
    meta = lines[1] if lines[1].startswith('#') else ''
    rows = [dict(zip(hdr, l.split('\t'))) for l in lines[1:] if l and not l.startswith('#')]
    return hdr, meta, rows


def main():
    vpath, tsv, out = sys.argv[1:4]
    data = json.load(open(vpath))
    ik = {v['inkind_id']: v for v in data['venues'] if v['inkind']}
    hdr, meta, rows = read_tsv(tsv)
    by_id = {int(r['location_id']): r for r in rows}
    metro = {i: r for i, r in by_id.items() if r['city'].strip() in METRO}
    rep = {'meta': meta, 'tn_rows': len(rows), 'metro_rows': len(metro),
           'status_counts': dict(collections.Counter(r['status'] for r in rows)),
           'metro_by_city': dict(collections.Counter(r['city'] for r in metro.values())),
           'outside_metro_by_city': dict(collections.Counter(r['city'] for i, r in by_id.items() if i not in metro)),
           'gone': [], 'not_open': [], 'new': [], 'changed': [], 'unchanged': 0}
    for iid, v in sorted(ik.items()):
        r = by_id.get(iid)
        if r is None:
            rep['gone'].append({'id': v['id'], 'name': v['name'], 'zone': v['zone'], 'address': v['address'],
                                'city': v['city'], 'why': 'not on the roster'})
            continue
        if r['status'] != 'Open' or r.get('selling', 'true') not in ('true', 'True', '1'):
            rep['not_open'].append({'id': v['id'], 'name': v['name'], 'status': r['status'], 'selling': r.get('selling')})
        diffs = {}
        addr = r['address'].lstrip(': ').strip()
        if addr != v['address']:
            diffs['address'] = [v['address'], addr]
        if r['name'] != v['name']:
            diffs['name'] = [v['name'], r['name']]
        if (r.get('purchase_page_link') or '') and r['purchase_page_link'] != v.get('inkind_url'):
            diffs['inkind_url'] = [v.get('inkind_url'), r['purchase_page_link']]
        if r['city'] != v['city']:
            diffs['city'] = [v['city'], r['city']]
        if r.get('zip_code') and r['zip_code'] != v['zip']:
            diffs['zip'] = [v['zip'], r['zip_code']]
        try:
            dlat = abs(float(r['latitude']) - v['lat']) + abs(float(r['longitude']) - v['lon'])
        except ValueError:
            dlat = 0
        if dlat > 0.002:
            diffs['latlon'] = [[v['lat'], v['lon']], [float(r['latitude']), float(r['longitude'])]]
        if diffs:
            rep['changed'].append({'id': v['id'], 'name': v['name'], 'zone': v['zone'], 'diffs': diffs})
        else:
            rep['unchanged'] += 1
    for iid, r in sorted(metro.items()):
        if iid not in ik:
            rep['new'].append({'inkind_id': iid, 'name': r['name'], 'city': r['city'], 'address': r['address'],
                               'zip': r.get('zip_code'), 'lat': r['latitude'], 'lon': r['longitude'],
                               'status': r['status'], 'selling': r.get('selling'),
                               'inkind_url': r.get('purchase_page_link'), 'brand_slug': r.get('brand_slug')})
    json.dump(rep, open(out, 'w'), indent=1, ensure_ascii=False)
    print('TN rows %d, metro %d; on radar %d: gone %d, not open/selling %d, changed %d, unchanged %d; new %d' % (
        len(rows), len(metro), len(ik), len(rep['gone']), len(rep['not_open']), len(rep['changed']),
        rep['unchanged'], len(rep['new'])))
    print('metro by city:', rep['metro_by_city'])
    print('outside metro:', rep['outside_metro_by_city'])
    for k in ('gone', 'not_open', 'changed', 'new'):
        for x in rep[k]:
            print(k.upper(), json.dumps(x, ensure_ascii=False))


if __name__ == '__main__':
    main()
