#!/usr/bin/env python3
"""fix37 C1: add the inKind venues new on the 2026-12-08 roster, from their research (refresh-20261023/BRIEF-v2.md shape).

Usage: python3 add_inkind_20261208.py <venues file> <roster diff JSON> <research JSON> <hoods JSON> <out file>
                                      [--date YYYY-MM-DD] [--skip id,id] [--merge ik-N=nv-id,...]

- The roster diff (diff_roster.py) gives name, address, city, zip, point and link; the research gives the site, hours,
  windows, verified_no_hh and lunch_checked (merge_20261023b.py's rules: a window needs days, a start, an end and a
  source; confidence defaults to low; "close" stays literal).
- The hoods JSON maps each inKind id to its hood, set by hand from the address (v1.16 rule). Its zone follows the hood;
  an outer-town venue lands in `outer` (fix38 re-zones it).
- A venue whose research says still_operating false, or one in --skip, is not added and is printed.
- --merge: a new inKind row that is already listed as a non-inKind venue (the merge's dedupe rule: same street and a
  similar name, or the same name within 0.15 mi). The inKind record takes over the listed venue's windows, hours,
  site, hood/zone and point (re-checked this run, so better sourced than the new research), and the non-inKind
  record goes. Printed as MERGED.
- Key order follows an existing inKind venue's. The result is validated with logic.js before it is written.
"""
import json, os, re, subprocess, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
WEEK = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
KEYS = ['id', 'inkind_id', 'name', 'city', 'neighborhood', 'hood', 'zone', 'address', 'zip', 'lat', 'lon', 'tz', 'inkind',
        'inkind_url', 'official_site', 'status', 'hours', 'hours_source', 'hours_confidence', 'hours_notes', 'windows',
        'verified_no_hh', 'checked', 'disagreements', 'notes', 'lunch_checked', 'neighborhood_source']
WIN_KEYS = ['days', 'start', 'end', 'area', 'kind', 'deals', 'sources', 'last_verified', 'corroborated', 'confidence', 'notes']


def node(cmd, payload):
    r = subprocess.run(['node', os.path.join(REPO, 'data-src', 'refresh-20261102', 'v2zone_helper.js'), cmd],
                       input=json.dumps(payload), capture_output=True, text=True)
    if r.returncode:
        sys.exit('helper %s: %s' % (cmd, r.stderr))
    return json.loads(r.stdout)


def zone_of(hood):
    r = subprocess.run(['node', '-e', 'const L=require(%r);process.stdout.write(JSON.stringify(L.zoneOf(%r)||null))' % (
        os.path.join(REPO, 'logic.js'), hood)], capture_output=True, text=True)
    return json.loads(r.stdout)


def hm(t):
    if t in (None, ''):
        return None
    if t == 'close':
        return 'close'
    m = re.fullmatch(r'(\d{1,2}):(\d{2})', str(t).strip())
    if not m:
        return None
    h = int(m.group(1)) % 24
    return '%02d:%s' % (h, m.group(2))


def norm_hours(h):
    if not isinstance(h, dict):
        return None
    out = {}
    for d in WEEK:
        rs = []
        for r in h.get(d) or []:
            a, b = hm(r[0]), hm(r[1])
            if a and b and a != 'close' and b != 'close':
                rs.append([a, b])
        if rs:
            out[d] = rs
    return out or None


def norm_window(w, date):
    days = sorted({d for d in (w.get('days') or []) if d in WEEK}, key=WEEK.index)
    start, end = hm(w.get('start')), hm(w.get('end'))
    srcs = [s for s in (w.get('sources') or []) if isinstance(s, str) and s.startswith('http')]
    deals = []
    for d in w.get('deals') or []:
        if d.get('type') in ('food', 'drink') and (d.get('desc') or '').strip():
            p = d.get('price')
            p = (p if str(p).startswith('$') else '$' + str(p)) if p not in (None, '', 'null') else None
            deals.append({'type': d['type'], 'desc': d['desc'].strip()[:140], 'price': p})
    if not days or not start or start == 'close' or not end or not srcs or w.get('kind') not in ('happy_hour', 'special', 'lunch'):
        return None
    conf = w.get('confidence') if w.get('confidence') in ('high', 'med', 'low') else 'low'
    out = {'days': days, 'start': start, 'end': end, 'area': w.get('area') if w.get('area') not in ('null', '') else None,
           'kind': w['kind'], 'deals': deals, 'sources': srcs, 'last_verified': w.get('last_verified'),
           'corroborated': bool(w.get('corroborated')), 'confidence': conf, 'notes': w.get('notes') or ''}
    return {k: out[k] for k in WIN_KEYS}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    date = sys.argv[sys.argv.index('--date') + 1] if '--date' in sys.argv else datetime.date.today().isoformat()
    skip_arg = sys.argv[sys.argv.index('--skip') + 1] if '--skip' in sys.argv else ''
    merge_arg = sys.argv[sys.argv.index('--merge') + 1] if '--merge' in sys.argv else ''
    skip = set(skip_arg.split(',')) - {''}
    merge = dict(x.split('=') for x in merge_arg.split(',') if x)
    for x in (date, skip_arg, merge_arg):
        if x and x in args:
            args.remove(x)
    vpath, dpath, rpath, hpath, out = args
    data = json.load(open(vpath))
    diff = json.load(open(dpath))
    research = {int(r['id']): r for r in json.load(open(rpath))['venues']}
    hoods = json.load(open(hpath))
    have = {v['id'] for v in data['venues']}
    added, skipped, dropped_w, merged = [], [], [], []
    for row in diff['new']:
        iid = int(row['inkind_id'])
        vid = 'ik-%d' % iid
        r = research.get(iid)
        if vid in have:
            sys.exit('%s already listed' % vid)
        if str(iid) in skip or vid in skip:
            skipped.append((vid, row['name'], 'skipped by the executor'))
            continue
        if r is None:
            sys.exit('no research for %s %s' % (vid, row['name']))
        if r.get('still_operating') is False:
            skipped.append((vid, row['name'], 'closed per research'))
            continue
        hood = hoods[vid]
        zone = zone_of(hood)
        if not zone:
            sys.exit('%s: hood %r has no zone' % (vid, hood))
        h = norm_hours(r.get('hours'))
        conf = r.get('hours_confidence') if r.get('hours_confidence') in ('high', 'med', 'low') else 'low'
        srcs = '; '.join(s.get('url', '') for s in (r.get('hours_sources') or [])[:2])
        wins = []
        for w in r.get('windows') or []:
            nw = norm_window(w, date)
            if nw:
                wins.append(nw)
            else:
                dropped_w.append((vid, row['name'], w))
        has_hh = any(w['kind'] == 'happy_hour' for w in wins)
        v = {'id': vid, 'inkind_id': iid, 'name': row['name'].strip(), 'city': row['city'].strip(), 'neighborhood': hood,
             'hood': hood, 'zone': zone, 'address': row['address'].lstrip(': ').strip(), 'zip': (row.get('zip') or '').strip(),
             'lat': float(row['lat']), 'lon': float(row['lon']), 'tz': 'America/Chicago', 'inkind': True,
             'inkind_url': row['inkind_url'], 'official_site': r.get('official_site'), 'status': 'open',
             'hours': h or {}, 'hours_source': ('researched %s (%s confidence): %s' % (date, conf, srcs)) if h else 'none found %s' % date,
             'hours_confidence': conf if h else 'low', 'hours_notes': r.get('hours_notes') or None, 'windows': wins,
             'verified_no_hh': (not has_hh) and bool(r.get('verified_no_hh')), 'checked': date,
             'disagreements': r.get('disagreements') or [], 'notes': r.get('notes') or '',
             'lunch_checked': bool(r.get('lunch_checked')), 'neighborhood_source': 'address (fix37)'}
        if vid in merge:
            old = [x for x in data['venues'] if x['id'] == merge[vid]]
            if len(old) != 1:
                sys.exit('merge %s: %s not found' % (vid, merge[vid]))
            old = old[0]
            for k in ('windows', 'hours', 'hours_source', 'hours_confidence', 'hours_notes', 'official_site', 'neighborhood',
                      'hood', 'zone', 'address', 'zip', 'lat', 'lon'):
                if old.get(k) not in (None, ''):
                    v[k] = old[k]
            v['verified_no_hh'] = not any(w['kind'] == 'happy_hour' for w in v['windows'])
            v['notes'] = ('Listed as non-inKind venue %s until %s, when it joined inKind; its windows, hours and point carry over. '
                          % (old['id'], date)) + (v.get('notes') or '')
            data['venues'].remove(old)
            merged.append((vid, v['name'], old['id']))
        v = {k: v[k] for k in KEYS if v.get(k) is not None or k in ('official_site',)}
        data['venues'].append(v)
        added.append(v)
    data['generated'] = date
    cov = data.get('coverage')
    if isinstance(cov, dict):
        n_ik = sum(1 for v in data['venues'] if v['inkind'])
        cov['text'] = re.sub(r'^\d+ inKind partners in the Nashville metro per inKind map API \d{4}-\d\d-\d\d',
                             '%d inKind partners in the Nashville metro per inKind map API %s' % (n_ik, date), cov['text'])
        n_nv = sum(1 for v in data['venues'] if not v['inkind'])
        cov['text'] = re.sub(r'v2: \d+ non-inKind venues', 'v2: %d non-inKind venues' % n_nv, cov['text'])
        if 'fix37' not in cov['text']:
            cov['text'] += ' | fix37 (%s): every window\'s source re-opened, closure check on every non-inKind venue' % date
    tmp = out + '.tmp'
    json.dump(data, open(tmp, 'w'), indent=1, ensure_ascii=False)
    res = node('validate', {'path': tmp})
    if res['errors']:
        os.remove(tmp)
        sys.exit('validate failed, nothing written:\n  ' + '\n  '.join(res['errors'][:40]))
    os.replace(tmp, out)
    for v in added:
        print('ADDED %s | %s | %s | %s/%s | windows %d (hh %s) | no_hh %s' % (
            v['id'], v['name'], v['address'], v['hood'], v['zone'], len(v['windows']),
            any(w['kind'] == 'happy_hour' for w in v['windows']), v['verified_no_hh']))
    for m in merged:
        print('MERGED %s | %s | replaces non-inKind %s' % m)
    for s in skipped:
        print('NOT ADDED %s | %s | %s' % s)
    for d in dropped_w:
        print('WINDOW DROPPED (unrenderable) %s | %s | %s' % (d[0], d[1], json.dumps(d[2])[:200]))
    print('lint warnings: %d' % len(res['warnings']))


if __name__ == '__main__':
    main()
