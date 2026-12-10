#!/usr/bin/env python3
"""fix39: split Murfreesboro & Smyrna's leads into four S1 batches (block S1: "split the leads evenly").

Reads leads/leads-rutherford.json (fix38 C2, 32 leads; not rebuilt) and leads/discovery-rutherford.json (fix39's light
discovery, leads only, deduped against the leads file and every listed venue). Writes batch1..4-leads.json here, in the
lead shape the researchers get (hood_guess, zone, name, neighborhood_text, address, guides, site).
Batches are dealt round-robin after sorting by town then name, so each batch mixes towns and chains split up.
"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
L = os.path.join(H, '..', '..', 'leads')
leads = json.load(open(os.path.join(L, 'leads-rutherford.json')))
disc_path = os.path.join(L, 'discovery-rutherford.json')
disc = json.load(open(disc_path)).get('accepted', []) if os.path.exists(disc_path) else []
rows = []
for l in leads:
    rows.append({k: l.get(k) for k in ('hood_guess', 'zone', 'name', 'neighborhood_text', 'address', 'guides', 'site')})
for l in disc:
    rows.append({'hood_guess': l['town'], 'zone': 'rutherford', 'name': l['name'], 'neighborhood_text': l['town'],
                 'address': l.get('address'), 'guides': [{'url': l['url'], 'confirmed': None}], 'site': l.get('site')})
# Two leads share a name (Buffalo Wild Wings, Murfreesboro and Smyrna): the batch name carries the town, so each
# researcher's `lead` (copied exactly) is unique for the combine step.
import collections
dupe = {n for n, k in collections.Counter(r['name'] for r in rows).items() if k > 1}
for r in rows:
    if r['name'] in dupe:
        r['name'] = '%s (%s)' % (r['name'], r['hood_guess'])
rows.sort(key=lambda r: (r['hood_guess'], r['name'].lower()))
batches = [[], [], [], []]
for i, r in enumerate(rows):
    batches[i % 4].append(r)
for i, b in enumerate(batches, 1):
    json.dump(b, open(os.path.join(H, 'batch%d-leads.json' % i), 'w'), indent=1, ensure_ascii=False)
    print('batch%d: %d leads: %s' % (i, len(b), '; '.join(r['name'] for r in b)))
print('total %d (%d from the leads file, %d from discovery)' % (len(rows), len(leads), len(disc)))
