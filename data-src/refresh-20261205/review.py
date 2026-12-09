#!/usr/bin/env python3
"""fix37: print one group's non-same results next to the current windows, for the executor's review."""
import json, sys
vfile, rfile = sys.argv[1:3]
V = {v['id']: v for v in json.load(open(vfile))['venues']}
d = json.load(open(rfile))
def wl(w): return '%s %s-%s %s area=%s deals=%s' % (','.join(w['days']), w['start'], w['end'], w['kind'], w.get('area'),
    '; '.join('%s%s' % (x['desc'], '' if x.get('price') in (None, '') else ' [%s]' % x['price']) for x in w.get('deals', [])))
for rv in d['venues']:
    v = V[rv['id']]
    lines = []
    for r in rv.get('windows', []):
        if r['result'] == 'same' and not r.get('venue_source') and not r.get('posted_week_now'):
            continue
        w = v['windows'][r['index']]
        lines.append('  w%d %s  NOW: %s' % (r['index'], r['result'].upper(), wl(w)))
        if r.get('new'): lines.append('      NEW: ' + wl(dict(r['new'], kind=r['new'].get('kind', w['kind']))))
        for k in ('what_changed', 'source_opened', 'quote', 'venue_source', 'posted_week_now', 'gone_evidence', 'tried'):
            if r.get(k): lines.append('      %s: %s' % (k, json.dumps(r[k], ensure_ascii=False)[:400]))
    h = rv.get('hours') or {}
    if h.get('result') in ('changed', 'couldnt_load'):
        lines.append('  HOURS %s src=%s new=%s quote=%s' % (h['result'], h.get('source'), json.dumps(h.get('new_hours')), (h.get('quote') or '')[:200]))
    nh = rv.get('no_hh') or {}
    if nh.get('result') in ('found', 'couldnt_load'):
        lines.append('  NO_HH %s %s %s' % (nh['result'], nh.get('source_opened'), json.dumps(nh.get('window'))[:400]))
    for k in ('watch_answer', 'closure_sign'):
        if rv.get(k): lines.append('  %s: %s' % (k.upper(), json.dumps(rv[k], ensure_ascii=False)[:600]))
    if lines:
        print('%s | %s | %s' % (v['id'], v['name'], 'inKind' if v['inkind'] else 'nv'))
        print('\n'.join(lines))
