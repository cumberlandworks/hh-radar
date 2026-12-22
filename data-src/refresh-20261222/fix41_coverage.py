"""fix41: the coverage text and `generated` of the last file in the chain (in place)."""
import json, re, sys
p = sys.argv[1]; d = json.load(open(p)); V = d['venues']; t = d['coverage']['text']
ik = sum(v['inkind'] for v in V)
t = re.sub(r'\d+ inKind partners in the Nashville metro per inKind map API [\d-]+', '%d inKind partners in the Nashville metro per inKind map API 2026-12-22' % ik, t)
t = re.sub(r'\d+ non-inKind venues', '%d non-inKind venues' % (len(V) - ik), t)
if 'fix41' not in t:
    t += ' | fix41 (2026-12-22): every window re-opened again (a 60-window sample drifted 13%), closure check, posted holiday closures'
d['coverage']['text'] = t; d['generated'] = '2026-12-22'
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(t)
