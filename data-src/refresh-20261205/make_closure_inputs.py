#!/usr/bin/env python3
"""fix37 C3: the closure check's venue lists (BRIEF-closure-check.md, unchanged), all non-inKind venues, two halves.

Usage: python3 make_closure_inputs.py <venues file> <out folder>
A name that two venues share gets its address in brackets, since the brief keys results by name.
"""
import collections, json, os, sys

src, out = sys.argv[1:3]
data = json.load(open(src))
nv = [v for v in data['venues'] if not v['inkind']]
dup = {n for n, c in collections.Counter(v['name'] for v in nv).items() if c > 1}
rows = [{'id': v['id'], 'name': v['name'] + (' [%s]' % v['address'] if v['name'] in dup else ''),
         'address': v['address'], 'city': v['city'], 'zip': v['zip'], 'official_site': v.get('official_site')}
        for v in nv]
half = (len(rows) + 1) // 2
os.makedirs(out, exist_ok=True)
for i, part in enumerate((rows[:half], rows[half:]), 1):
    json.dump(part, open(os.path.join(out, 'closure-todo-%d.json' % i), 'w'), indent=1, ensure_ascii=False)
    print('closure-todo-%d.json' % i, len(part))
print('shared names:', sorted(dup))
