#!/usr/bin/env python3
"""fix41: Pooky Jane's point and hood. geocode_v2zone.py had no hit under the postal city "Old Hickory"; Nominatim's
house hit for "4957 Lebanon Pike, 37138" (place 398016622, 2026-12-22) is used. Hood by ZIP (townHoodFor): Hermitage."""
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'geocoded-southeast-b.json'); d = json.load(open(p))
v = d['added'][0]; v.update(lat=36.2158710, lon=-86.5865952, hood='Hermitage')
v['geocode'] = {'query': '4957 Lebanon Pike, 37138', 'match': 'house', 'display_name': '4957, Lebanon Pike, Sherwood Forest, Nashville, 37138', 'by': 'executor fix41'}
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
