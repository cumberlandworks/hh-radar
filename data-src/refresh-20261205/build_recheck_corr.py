#!/usr/bin/env python3
"""fix37 C2: turn the December re-check results into an apply_corrections.py file, plus a tally.

Usage: python3 build_recheck_corr.py <venues file> <results dir> <overrides JSON> <out corrections> <out tally JSON>
                                     [--date YYYY-MM-DD]

Reads research/recheck/results/*.json (BRIEF-recheck.md shape) after the Chrome retries were folded in
(research/recheck/chrome-retry-results.json, applied through the overrides file). The overrides file is the
executor's review: a list of
  {"id", "index", "result": "same|changed|gone|couldnt_load", "new": {...}?, "what_changed"?, "source_opened"?,
   "quote"?, "venue_source"?, "posted_week_now"?, "verify_reason"?, "note"?}     replaces one window's result;
  {"id", "add_window": {...}, "why"}                                             a window the source now shows;
  {"id", "hours": {...result...}}                                                replaces a venue's hours result;
  {"id", "no_hh": {...result...}}                                                replaces a no_hh result;
  {"id", "skip_window": index, "why"}                                            leave a window untouched.
  {"id", "remove_venue": true, "reason", "url", "why"}                           a removal decided in review.

What each result becomes (all entries go through apply_corrections.py, which validates):
  same          last_verified = date. The source that settled it moves first (or is added); a non-inKind source
                gets `seen` = date. A guide-only window that only the guide re-confirmed keeps its dates.
  changed       days/start/end/area/kind/deals from the source; the change goes in `research_notes` (non-inKind)
                or `notes` (inKind) as "Dec 2026 re-check: ...".
  gone          the window is dropped (after its venue's other edits; highest index first). A non-inKind venue
                left with no happy hour is removed; an inKind venue left with none gets verified_no_hh.
  couldnt_load  (after the Chrome retry) confidence low, verify_reason "Couldn't re-check the source in Dec 2026";
                listed for the watchlist.
  venue_source  (guide-only switch) the venue/social URL goes first; a `low` that came only from the guide goes to
                `med`, unless the window has posted_week.
"""
import glob, json, os, re, sys, urllib.parse

GUIDE_DOMS = ('nashvilleguru.com', 'do615.com', 'thelocalround.com', 'opentable.', 'yelp.com', 'google.com',
              'nashvillescene.com', 'visitmusiccity.com', 'tripadvisor.', 'totalhappyhour.com')
SOCIAL_DOMS = ('instagram.com', 'facebook.com', 'tiktok.com')
TAG = 'Dec 2026 re-check: '


def dom(u):
    return urllib.parse.urlparse(u or '').netloc.lower().replace('www.', '')


def src_kind(u):
    d = dom(u)
    if any(g in d for g in GUIDE_DOMS):
        return 'guide'
    if any(s in d for s in SOCIAL_DOMS):
        return 'social'
    return 'venue'


def price_nv(p):
    if p is None:
        return None
    if isinstance(p, (int, float)):
        return p
    m = re.fullmatch(r'\s*\$?\s*(\d+(?:\.\d+)?)\s*', str(p))
    if not m:
        return None
    x = float(m.group(1))
    return int(x) if x == int(x) else x


def norm_deals(deals, inkind):
    out = []
    for d in deals or []:
        if d.get('type') not in ('food', 'drink') or not (d.get('desc') or '').strip():
            continue
        p = d.get('price')
        if inkind:
            p = ('$' + str(p) if re.fullmatch(r'\d+(\.\d+)?', str(p)) else str(p)) if p not in (None, '') else None  # fix41: never "$50% off"
        else:
            p = price_nv(p)
        out.append({'type': d['type'], 'desc': d['desc'].strip()[:140], 'price': p})
    return out


def src_url(s):
    return s if isinstance(s, str) else s['url']


def reorder_sources(w, url, inkind, date, kind=None):
    """`url` first; non-inKind sources are dicts {url, kind, seen, confirmed}."""
    old = list(w.get('sources') or [])
    hit = [s for s in old if src_url(s) == url]
    rest = [s for s in old if src_url(s) != url]
    if inkind:
        return [url] + rest
    if hit:
        s = dict(hit[0])
        if s.get('kind') != 'guide':
            s['seen'] = date
    else:
        s = {'url': url, 'kind': kind or src_kind(url), 'seen': date, 'confirmed': None}
    return [s] + rest


def append_note(w, inkind, text):
    key = 'notes' if inkind else ('research_notes' if isinstance(w.get('research_notes'), str) else 'notes')
    if not inkind and key == 'notes':
        # a non-inKind window without research_notes: put the record there, so the card's reader note stays as is
        key = 'research_notes'
        base = ''
    else:
        base = (w.get(key) or '').strip()
    return key, (base + (' ' if base else '') + TAG + text.strip()).strip()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    date = sys.argv[sys.argv.index('--date') + 1] if '--date' in sys.argv else '2026-12-08'
    if '--date' in sys.argv:
        args.remove(date)
    vpath, rdir, opath, out, tally_out = args
    data = json.load(open(vpath))
    V = {v['id']: v for v in data['venues']}
    res = {}
    for f in sorted(glob.glob(os.path.join(rdir, '*.json'))):
        for rv in json.load(open(f))['venues']:
            old = res.get(rv['id'])
            if old:  # fix41: a venue's windows may be split over several result files
                rv = dict(rv, windows=old.get('windows', []) + rv.get('windows', []))
                if ((rv.get('hours') or {}).get('result') or 'skipped') == 'skipped':
                    rv['hours'] = old.get('hours')
            res[rv['id']] = rv
    ov = json.load(open(opath)) if os.path.exists(opath) else []
    win_ov = {(o['id'], o['index']): o for o in ov if 'index' in o and 'result' in o}
    skip = {(o['id'], o['skip_window']) for o in ov if 'skip_window' in o}
    adds = [o for o in ov if 'add_window' in o]
    hours_ov = {o['id']: o['hours'] for o in ov if 'hours' in o}
    nohh_ov = {o['id']: o['no_hh'] for o in ov if 'no_hh' in o}
    rm_ov = {o['id']: o for o in ov if o.get('remove_venue')}

    corr, removals, tally = [], [], {'same': 0, 'changed': 0, 'gone': 0, 'couldnt_load': 0, 'skipped': 0,
                                     'guide_switch': 0, 'guide_same_kept_dates': 0, 'hours': {}, 'no_hh': {},
                                     'missing_windows': [], 'missing_venues': [], 'by_zone': {}, 'watch_couldnt': [],
                                     'gone_list': [], 'changed_list': [], 'removed_venues': [], 'became_no_hh': []}
    for vid, v in V.items():
        rv = res.get(vid)
        if rv is None:
            tally['missing_venues'].append(vid)
            continue
        z = tally['by_zone'].setdefault(v['zone'], {'same': 0, 'changed': 0, 'gone': 0, 'couldnt_load': 0})
        ik = v['inkind']
        rw = {w['index']: w for w in rv.get('windows', [])}
        gone_idx = []
        for i, w in enumerate(v['windows']):
            if (vid, i) in skip:
                tally['skipped'] += 1
                continue
            r = dict(rw.get(i) or {})
            if (vid, i) in win_ov:
                r.update(win_ov[(vid, i)])
            if not r.get('result'):
                tally['missing_windows'].append('%s w%d' % (vid, i))
                continue
            res_ = r['result']
            tally[res_] += 1
            z[res_] += 1
            guide_only = all(src_kind(src_url(s)) == 'guide' or (isinstance(s, dict) and s.get('kind') == 'guide')
                             for s in w.get('sources') or [])
            vs = r.get('venue_source')
            settled = r.get('source_opened')
            if res_ == 'same':
                st = {}
                if vs:
                    st['sources'] = reorder_sources(w, vs, ik, date, 'venue' if src_kind(vs) != 'social' else 'social')
                    tally['guide_switch'] += 1
                    if w.get('confidence') == 'low' and not w.get('posted_week') and guide_only:
                        st['confidence'] = 'med'
                        if w.get('verify_reason'):
                            st['verify_reason'] = None
                elif settled and src_kind(settled) != 'guide':
                    st['sources'] = reorder_sources(w, settled, ik, date)
                elif guide_only:
                    tally['guide_same_kept_dates'] += 1
                    continue
                if r.get('posted_week_now'):
                    st['posted_week'] = r['posted_week_now']
                for k in ('confidence', 'verify_reason'):
                    if k in r and (vid, i) in win_ov:
                        st[k] = r[k]
                if r.get('note') and (vid, i) in win_ov:
                    key, txt = append_note(w, ik, r['note'])
                    st[key] = txt
                if r.get('set') and (vid, i) in win_ov:  # the executor's direct field edits (notes rewritten, say)
                    st.update(r['set'])
                corr.append({'id': vid, 'window_index': i, 'set': st, 'why': 'same: ' + (settled or '')})
            elif res_ == 'changed':
                n = r.get('new') or {}
                st = {k: n[k] for k in ('days', 'start', 'end', 'area', 'kind') if k in n and n[k] not in (None, '')}
                if 'area' in n and n['area'] in (None, ''):
                    st['area'] = None
                if 'deals' in n:
                    st['deals'] = norm_deals(n['deals'], ik)
                key, txt = append_note(w, ik, r.get('what_changed') or 'changed')
                st[key] = txt
                url = vs or settled
                if url:
                    st['sources'] = reorder_sources(w, url, ik, date)
                    if vs:
                        tally['guide_switch'] += 1
                    if w.get('confidence') == 'low' and src_kind(url) != 'guide' and not w.get('posted_week') and guide_only:
                        st['confidence'] = 'med'
                        if w.get('verify_reason'):
                            st['verify_reason'] = None
                if r.get('posted_week_now'):
                    st['posted_week'] = r['posted_week_now']
                for k in ('verify_reason', 'confidence'):  # an override may also clear a stale reason (None)
                    if k in r and ((vid, i) in win_ov or r[k]):
                        st[k] = r[k]
                if r.get('set') and (vid, i) in win_ov:
                    st.update(r['set'])
                corr.append({'id': vid, 'window_index': i, 'set': st, 'why': 'changed: ' + (r.get('what_changed') or '')})
                tally['changed_list'].append({'id': vid, 'name': v['name'], 'zone': v['zone'], 'index': i,
                                              'what': r.get('what_changed'), 'source': url})
            elif res_ == 'gone':
                gone_idx.append(i)
                tally['gone_list'].append({'id': vid, 'name': v['name'], 'zone': v['zone'], 'index': i,
                                           'window': '%s %s-%s %s' % (','.join(w['days']), w['start'], w['end'], w['kind']),
                                           'evidence': r.get('gone_evidence'), 'source': settled,
                                           'tried': r.get('tried')})
            elif res_ == 'couldnt_load':
                st = {'confidence': 'low', 'verify_reason': r.get('verify_reason') or "Couldn't re-check the source in Dec 2026"}
                corr.append({'id': vid, 'window_index': i, 'set': st, 'annotate': True,
                             'why': 'couldnt_load: ' + json.dumps(r.get('tried'))[:200]})
                tally['watch_couldnt'].append({'id': vid, 'name': v['name'], 'zone': v['zone'], 'index': i,
                                               'window': '%s %s-%s' % (','.join(w['days']), w['start'], w['end']),
                                               'tried': r.get('tried')})
        for o in adds:
            if o['id'] == vid:
                aw = dict(o['add_window'])
                aw['deals'] = norm_deals(aw.get('deals'), ik)
                if not ik:
                    aw['sources'] = [s if isinstance(s, dict) else {'url': s, 'kind': src_kind(s), 'seen': date, 'confirmed': None}
                                     for s in aw.get('sources', [])]
                corr.append({'id': vid, 'add_window': aw, 'why': o.get('why', 'added')})
        # hours
        h = dict(rv.get('hours') or {})
        if vid in hours_ov:
            h.update(hours_ov[vid])
        hr = h.get('result') or 'skipped'
        tally['hours'][hr] = tally['hours'].get(hr, 0) + 1
        if hr == 'changed' and h.get('new_hours'):
            corr.append({'id': vid, 'venue_set': {
                'hours': h['new_hours'],
                'hours_source': 'researched %s (med confidence): %s' % (date, h.get('source') or ''),
                'hours_confidence': 'med'}, 'why': 'hours changed: ' + (h.get('quote') or '')})
        # no_hh
        if not v['windows']:
            nh = dict(rv.get('no_hh') or {})
            if vid in nohh_ov:
                nh.update(nohh_ov[vid])
            r = nh.get('result') or 'missing'
            tally['no_hh'][r] = tally['no_hh'].get(r, 0) + 1
            if r == 'found' and nh.get('window'):
                aw = dict(nh['window'])
                aw['deals'] = norm_deals(aw.get('deals'), True)
                aw.setdefault('sources', [nh.get('source_opened')])
                aw.setdefault('corroborated', False)
                aw.setdefault('confidence', 'med')
                aw.setdefault('notes', TAG + 'found on ' + (nh.get('source_opened') or '') + '. ' + (nh.get('quote') or ''))
                corr.append({'id': vid, 'add_window': aw, 'venue_set': {'verified_no_hh': False},
                             'why': 'no_hh found: ' + (nh.get('quote') or '')})
        # gone windows: drop highest index first, after the venue's other edits
        if vid in rm_ov:
            o = rm_ov[vid]
            removals.append({'id': vid, 'remove': True, 'reason': o['reason'], 'url': o['url'], 'why': o.get('why', '')})
            tally['removed_venues'].append({'id': vid, 'name': v['name'], 'zone': v['zone'], 'reason': o['reason'], 'url': o['url']})
            continue
        if gone_idx:
            left_hh = [w for j, w in enumerate(v['windows']) if j not in gone_idx and w['kind'] == 'happy_hour']
            added_hh = any(o['id'] == vid and o['add_window'].get('kind') == 'happy_hour' for o in adds)
            if not ik and not left_hh and not added_hh:
                g = [x for x in tally['gone_list'] if x['id'] == vid]
                removals.append({'id': vid, 'remove': True, 'reason': 'no happy hour any more (Dec 2026 re-check)',
                                 'url': (g[0].get('source') or v.get('official_site')), 'why': '; '.join(
                                     (x.get('evidence') or '') for x in g)[:300]})
                tally['removed_venues'].append({'id': vid, 'name': v['name'], 'zone': v['zone'],
                                                'reason': 'no happy hour any more', 'url': g[0].get('source')})
                continue
            for i in sorted(gone_idx, reverse=True):
                g = [x for x in tally['gone_list'] if x['id'] == vid and x['index'] == i][0]
                removals.append({'id': vid, 'remove_window': i,
                                 'reason': 'Dec 2026 re-check: no longer posted (%s)' % (g.get('evidence') or '')[:200]})
            if ik and not left_hh and not added_hh:
                removals.append({'id': vid, 'venue_set': {'verified_no_hh': True}, 'why': 'last happy hour gone'})
                tally['became_no_hh'].append(vid)
    # a venue removed outright must not also have window edits
    gone_ids = {r['id'] for r in removals if r.get('remove')}
    corr = [c for c in corr if c['id'] not in gone_ids]
    json.dump(corr + removals, open(out, 'w'), indent=1, ensure_ascii=False)
    json.dump(tally, open(tally_out, 'w'), indent=1, ensure_ascii=False)
    print('entries %d (+%d removals); same %d changed %d gone %d couldnt_load %d skipped %d; guide switch %d; '
          'guide-only same kept dates %d' % (len(corr), len(removals), tally['same'], tally['changed'], tally['gone'],
                                             tally['couldnt_load'], tally['skipped'], tally['guide_switch'],
                                             tally['guide_same_kept_dates']))
    print('hours', tally['hours'], 'no_hh', tally['no_hh'])
    print('missing venues', tally['missing_venues'][:20], 'missing windows', tally['missing_windows'][:20])


if __name__ == '__main__':
    main()
