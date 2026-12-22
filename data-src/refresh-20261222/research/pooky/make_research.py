#!/usr/bin/env python3
"""fix41 C4: Pooky Janes (Old Hickory). The watchlist said "If it posts one, add it"; its own specials page now does
(Chrome read 2026-12-22, closure/banner-results.json). Writes research/research-southeast-b.json (BRIEF-v2zone shape)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = '2026-12-22'
S = [{'url': 'https://pookyjanes.com/specials', 'kind': 'venue', 'seen': D, 'confirmed': None}]
f = lambda a, b: [[a, b]]
v = {'lead': 'Pooky Janes Kitchen & Pub', 'name': "Pooky Jane's Kitchen & Pub", 'city': 'Old Hickory', 'neighborhood': 'Hermitage',
 'address': '4957 Lebanon Pike', 'zip': '37138', 'status': 'open', 'official_site': 'https://pookyjanes.com/',
 'hours': {'TUE': f('11:00', '22:00'), 'WED': f('11:00', '22:00'), 'THU': f('11:00', '22:00'), 'FRI': f('11:00', '00:00'), 'SAT': f('11:00', '00:00'), 'SUN': f('11:00', '21:00')},
 'hours_confidence': 'med', 'hours_source': 'Google listing (Chrome) ' + D + '; the venue site posts no hours',
 'windows': [
  {'days': ['WED', 'THU', 'FRI'], 'start': '15:00', 'end': '19:00', 'area': None, 'kind': 'happy_hour',
   'deals': [{'type': 'drink', 'desc': '$1 off beer, house wine and well liquors', 'price': None}], 'sources': S,
   'last_verified': D, 'corroborated': False, 'confidence': 'med'},
  {'days': ['TUE'], 'start': '11:00', 'end': '22:00', 'area': None, 'kind': 'special',
   'deals': [{'type': 'drink', 'desc': 'Two-for-one on all bar drinks (max 3 rounds per customer)', 'price': None}], 'sources': S,
   'last_verified': D, 'corroborated': False, 'confidence': 'med'}],
 'notes': 'Its own specials page posts both every week. 21 and over after 11pm.'}
json.dump({'added': [v], 'not_added': []}, open(os.path.join(H, '..', 'research-southeast-b.json'), 'w'), indent=1)
