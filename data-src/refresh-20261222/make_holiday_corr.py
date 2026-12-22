#!/usr/bin/env python3
"""fix41 C5: posted holiday changes -> corrections (temp_closed / paused), against the venues file given.

Usage: python3 make_holiday_corr.py <venues file> <manual JSON> <out corrections> <out table JSON>

Reads every `holiday` list the fix41 agents wrote (closure, banner, top40, recheck results). The manual file is the
executor's review: [{"id", "date", "what", "detail"?, "url", "note"?}] adds or replaces one venue+date;
{"id", "date", "skip": true, "why"} drops one; {"id", "closure": {...}} is a longer closure, used as is;
{"id", "pause_all": [from, to], "note", "url"} pauses every window of a venue on those dates.
  closed                 -> `temp_closed` {from, to, note, source}; Dec 24 + 25 closed become one range.
  no_happy_hour          -> `paused` on the venue's happy-hour windows that fall on that date.
  special hours          -> `paused` on each window they leave half or less of that day (a card that says "Live until
                            6pm" at a place that shut at 4 is worse than a lost last hour); a window they shorten by
                            less stays.
Entries whose text says "Inferred" are dropped unless the manual file restates them.
"""
import datetime, glob, json, os, re, sys, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, 'research')
DATES = ['2026-12-24', '2026-12-25', '2026-12-31', '2027-01-01']
DN = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
LBL = {'2026-12-24': 'Dec 24', '2026-12-25': 'Dec 25', '2026-12-31': 'Dec 31', '2027-01-01': 'Jan 1'}


def clock(t, ap_default=None):
    t = t.strip().lower().replace('.', '')
    if t in ('noon', '12 noon'):
        return 720
    if t == 'midnight':
        return 1440
    m = re.fullmatch(r'(\d{1,2})(?::(\d{2}))?\s*(am|pm)?', t)
    if not m:
        return None
    ap = m.group(3) or ap_default
    if not ap:
        return None
    return (int(m.group(1)) % 12 + (12 if ap == 'pm' else 0)) * 60 + int(m.group(2) or 0)


def span(s):
    """'11 AM-7 PM' -> (660, 1140); 'closes 3pm' -> (0, 900); None when there is no clock range."""
    s = (s or '').replace('\u2013', '-').replace('\u202f', ' ')
    tk = r'(noon|midnight|\d{1,2}(?::\d{2})?\s*(?:[ap]\.?m\.?)?)'
    m = re.search(tk + r'\s*(?:-|to|until)\s*' + tk, s, re.I)
    if m:
        b = clock(m.group(2))
        apb = re.search(r'([ap])\.?m', m.group(2), re.I)
        a = clock(m.group(1), (apb.group(1).lower() + 'm') if apb else None)
        if a is not None and b is not None:
            return a, (b if b > a else b + 1440)
    m = re.search(r'clos\w*\s*(?:early\s*)?(?:at|by)?\s*' + tk, s, re.I)
    if m and clock(m.group(1)):
        return 0, clock(m.group(1))
    return None


def collect(V):
    byname = {}
    for v in V.values():
        byname.setdefault(v['name'], []).append(v['id'])
    out = {}

    def add(vid, h, url, own):
        if h.get('date') in DATES:
            k = (vid, h['date'])
            if k not in out or (own and not out[k]['own']):
                out[k] = {'what': h.get('what'), 'detail': h.get('detail') or '', 'quote': h.get('quote') or '',
                          'url': h.get('url') or url, 'own': own}
    for f in sorted(glob.glob(R + '/closure/closure-results-*.json')):
        todo = {}
        for x in json.load(open(f.replace('results', 'todo'))):
            todo.setdefault(x['name'], []).append(x['id'])
        for nm, r in json.load(open(f)).items():
            for h in r.get('holiday') or []:
                ids = todo.get(nm) or byname.get(nm) or []
                if len(ids) != 1:
                    print('AMBIGUOUS', f[-8:], nm, ids)
                    continue
                add(ids[0], h, None, True)
    for f in ('closure/banner-results.json', 'holiday/top40-results.json'):
        for nm, r in json.load(open(os.path.join(R, f))).items():
            for h in r.get('holiday') or []:
                vid = r['id'] or (byname.get(nm, [None])[0] if len(byname.get(nm, [])) == 1 else None)
                if not vid:
                    print('NO ID', f, nm)
                    continue
                add(vid, h, 'https://www.google.com/search?q=' + urllib.parse.quote_plus(r['query']), False)
    for f in sorted(glob.glob(R + '/recheck/results/*.json')):
        for r in json.load(open(f))['venues']:
            for h in r.get('holiday') or []:
                add(r['id'], h, None, True)
    return out


def mins(t):
    return int(t[:2]) * 60 + int(t[3:])


def main():
    vf, mf, outc, outt = sys.argv[1:5]
    V = {v['id']: v for v in json.load(open(vf))['venues']}
    H = collect(V)
    for k in list(H):
        if 'inferred' in H[k]['detail'].lower():
            print('dropped (inferred)', k)
            del H[k]
    man = json.load(open(mf))
    whole = {m['id']: m['closure'] for m in man if 'closure' in m}  # a longer closure that covers the holiday dates
    H = {k: h for k, h in H.items() if k[0] not in whole or not whole[k[0]]['from'] <= k[1] <= whole[k[0]]['to']}
    for m in man:
        if 'closure' in m or 'pause_all' in m:
            continue
        k = (m['id'], m['date'])
        if m.get('skip'):
            H.pop(k, None)
        else:
            H[k] = {'what': m['what'], 'detail': m.get('detail', ''), 'quote': '', 'url': m['url'], 'own': True}
    corr = [{'id': i, 'temp_closed': c, 'why': 'fix41 C5'} for i, c in whole.items()]
    table = []
    for vid in sorted({k[0] for k in H}):
        if vid not in V:
            print('not on the radar:', vid)
            continue
        v = V[vid]
        closed = [d for d in DATES if (vid, d) in H and H[(vid, d)]['what'] == 'closed']
        runs = []
        for d in closed:
            if runs and (datetime.date.fromisoformat(d) - datetime.date.fromisoformat(runs[-1][-1])).days == 1 \
                    and H[(vid, d)]['url'] == H[(vid, runs[-1][0])]['url']:
                runs[-1].append(d)
            else:
                runs.append([d])
        for r in runs:
            note = 'Closed %s (posted holiday hours)' % (LBL[r[0]] if len(r) == 1 else LBL[r[0]] + '\u2013' + LBL[r[-1]].split()[1])
            corr.append({'id': vid, 'temp_closed': {'from': r[0], 'to': r[-1], 'note': note, 'source': H[(vid, r[0])]['url'],
                                                  'seen': '2026-12-22'}, 'why': 'fix41 C5'})
        pause = {}
        for d in DATES:
            h = H.get((vid, d))
            if not h:
                continue
            row = {'id': vid, 'name': v['name'], 'date': d, 'what': h['what'], 'detail': h['detail'] or h['quote'], 'url': h['url'], 'paused': [], 'cut': []}
            table.append(row)
            if h['what'] == 'closed':
                continue
            wd = DN[datetime.date.fromisoformat(d).weekday()]
            sp = span(h['detail']) or span(h['quote'])
            if h['what'] != 'no_happy_hour' and not sp:
                print('NO HOURS READ', vid, d, h)
                continue
            for i, w in enumerate(v['windows']):
                if wd not in w['days']:
                    continue
                if h['what'] == 'no_happy_hour':
                    if w['kind'] != 'happy_hour':
                        continue
                    note = 'No happy hour ' + LBL[d]
                else:
                    a = mins(w['start'])
                    b = sp[1] if w['end'] == 'close' else mins(w['end'])
                    if w['end'] != 'close' and b <= a:
                        b += 1440
                    if (min(b, sp[1]) - max(a, sp[0])) * 2 > b - a:
                        if a < sp[0] or b > sp[1]:
                            row['cut'].append(i)
                        continue
                    note = 'Posted hours that day: ' + (h['detail'] or h['quote'])
                pause.setdefault(i, []).append({'date': d, 'source': h['url'], 'note': note[:140]})
                row['paused'].append(i)
        for i, p in pause.items():
            corr.append({'id': vid, 'window_index': i, 'annotate': True, 'set': {'paused': p}, 'why': 'fix41 C5'})
    for m in man:
        if 'pause_all' not in m:
            continue
        a, b = map(datetime.date.fromisoformat, m['pause_all'])
        shut = {d for c in corr if c['id'] == m['id'] and 'temp_closed' in c for d in DATES if c['temp_closed']['from'] <= d <= c['temp_closed']['to']}
        days = [a + datetime.timedelta(n) for n in range((b - a).days + 1)]
        for i, w in enumerate(V[m['id']]['windows']):
            p = [{'date': d.isoformat(), 'source': m['url'], 'note': m['note']} for d in days if DN[d.weekday()] in w['days'] and d.isoformat() not in shut]
            if p:
                corr.append({'id': m['id'], 'window_index': i, 'annotate': True, 'set': {'paused': p}, 'why': 'fix41 C5: posted pause'})
    json.dump(corr, open(outc, 'w'), indent=1, ensure_ascii=False)
    json.dump(table, open(outt, 'w'), indent=1, ensure_ascii=False)
    for t in table:
        print('%-46s %s %-14s %-34s paused %s cut %s' % (t['id'][:46], LBL[t['date']], t['what'], t['detail'][:34], t['paused'], t['cut']))
    print('venues %d; closures %d; paused windows %d' % (len({t['id'] for t in table}), sum('temp_closed' in c for c in corr), sum('window_index' in c for c in corr)))


if __name__ == '__main__':
    main()
