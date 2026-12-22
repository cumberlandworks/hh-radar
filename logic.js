// hh-radar shared pure logic: window resolution + schema/semantic validation.
// No `new Date()` / `Date.now()` / `Math.random()` in here — every function takes
// its clock as an explicit argument so tests can inject it and results never rot.
// Loaded by index.html via <script src="logic.js"> and by Node (tests, validate.js)
// via require(). Works in both environments (no import/export syntax).
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.hhRadarLogic = factory();
  }
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var DAYS = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
  var DAY_INDEX = { MON: 0, TUE: 1, WED: 2, THU: 3, FRI: 4, SAT: 5, SUN: 6 };
  var HHMM_RE = /^([01][0-9]|2[0-3]):[0-5][0-9]$/;
  var YMD_RE = /^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$/;
  // Display names, here rather than in index.html because surprisePools composes
  // the Later label ("tomorrow — Sat", "Sunday") and the label is part of what the
  // pool means — the tests assert it.
  var DAY_SHORT = { MON: 'Mon', TUE: 'Tue', WED: 'Wed', THU: 'Thu', FRI: 'Fri', SAT: 'Sat', SUN: 'Sun' };
  var DAY_LONG = { MON: 'Monday', TUE: 'Tuesday', WED: 'Wednesday', THU: 'Thursday', FRI: 'Friday', SAT: 'Saturday', SUN: 'Sunday' };

  function parseHM(hm) {
    var parts = hm.split(':');
    return parseInt(parts[0], 10) * 60 + parseInt(parts[1], 10);
  }

  // dateInTz: {year, month, day, hour, minute, dayOfWeek} — dayOfWeek is one of DAYS,
  // already resolved to the venue's timezone wall-clock by the caller (index.html uses
  // Intl.DateTimeFormat; tests pass fixtures directly). This function does no tz math.
  function minutesSinceWeekStart(dateInTz) {
    return DAY_INDEX[dateInTz.dayOfWeek] * 1440 + dateInTz.hour * 60 + dateInTz.minute;
  }

  function lastCloseMinutes(hours, day) {
    var ranges = hours && hours[day];
    if (!ranges || ranges.length === 0) return null;
    var maxEnd = -1;
    for (var i = 0; i < ranges.length; i++) {
      // v1.20 C3: a range that ends past midnight ("17:00"-"00:00") ends after every
      // range that day; read as its clock time it would lose to a 3pm lunch close.
      var end = parseHM(ranges[i][1]);
      if (end <= parseHM(ranges[i][0])) end += 1440;
      if (end > maxEnd) maxEnd = end;
    }
    return maxEnd;
  }

  // Resolves a window's [start, end) into absolute minutes since the venue's week
  // start (MON 00:00 = 0), for the week containing `days[i]`. Returns one interval
  // per day in `days`. `end` may roll onto the next day.
  function resolveWindow(venue, win) {
    var out = [];
    for (var i = 0; i < win.days.length; i++) {
      var day = win.days[i];
      var dayBase = DAY_INDEX[day] * 1440;
      var startMin = dayBase + parseHM(win.start);
      var endMin;
      var warnings = [];
      var hoursForDay = venue.hours && venue.hours[day];
      if (!hoursForDay || hoursForDay.length === 0) warnings.push('closed-day-per-hours');
      if (win.end === 'close') {
        var close = lastCloseMinutes(venue.hours, day);
        if (close === null) {
          endMin = dayBase + 23 * 60 + 59;
          warnings.push('missing-hours-fallback-2359');
        } else {
          var closeAbs = dayBase + close;
          endMin = closeAbs <= startMin ? closeAbs + 1440 : closeAbs;
        }
      } else {
        var endHM = parseHM(win.end);
        endMin = dayBase + endHM;
        if (endHM <= parseHM(win.start)) endMin += 1440;
      }
      out.push({ day: day, startAbs: startMin, endAbs: endMin, warnings: warnings });
    }
    return out;
  }

  // t: absolute minutes since MON 00:00 for "now", already wrapped to [0, 10080).
  function isActive(venue, win, dateInTz) {
    var t = minutesSinceWeekStart(dateInTz);
    var intervals = resolveWindow(venue, win);
    for (var i = 0; i < intervals.length; i++) {
      var iv = intervals[i];
      if (inIntervalWrapped(t, iv.startAbs, iv.endAbs)) return true;
    }
    return false;
  }

  function inIntervalWrapped(t, start, end) {
    // Check t, t+10080, t-10080 against [start, end) to handle week-boundary wraps
    // (e.g. a SUN 22:00-02:00 window observed on MON 01:00).
    var candidates = [t, t + 10080, t - 10080];
    for (var i = 0; i < candidates.length; i++) {
      var c = candidates[i];
      if (c >= start && c < end) return true;
    }
    return false;
  }

  function minutesUntilWrapped(t, start) {
    var diff = start - t;
    while (diff < 0) diff += 10080;
    return diff;
  }

  // True if `win` is not active now but starts within `withinMin` minutes (default 120).
  // opts.excludeAllDay: treat an all-day window (see isAllDay) as never "starting soon".
  function startsWithin(venue, win, dateInTz, withinMin, opts) {
    if (withinMin === undefined) withinMin = 120;
    opts = opts || {};
    if (opts.excludeAllDay && isAllDay(venue, win)) return false;
    if (isActive(venue, win, dateInTz)) return false;
    var t = minutesSinceWeekStart(dateInTz);
    var intervals = resolveWindow(venue, win);
    for (var i = 0; i < intervals.length; i++) {
      var mins = minutesUntilWrapped(t, intervals[i].startAbs);
      if (mins <= withinMin) return true;
    }
    return false;
  }

  // Earliest future start (in minutes-from-now) across all windows of `venue`.
  // Returns {minutesFromNow, day, start} or null if venue has no windows.
  // opts.excludeAllDay: skip all-day windows entirely (they shouldn't win "next start").
  // opts.skipTempClosed (v1.13 C4): skip an occurrence whose start date is inside one of
  // the venue's `temp_closed` ranges. Needs a dated `dateInTz`; without one nothing is skipped.
  // opts.kinds (v1.21 C2): only windows of these kinds count (e.g. ['happy_hour']).
  function nextStart(venue, dateInTz, opts) {
    opts = opts || {};
    var t = minutesSinceWeekStart(dateInTz);
    var today = opts.skipTempClosed ? ymdOf(dateInTz) : null;
    var best = null;
    for (var w = 0; w < venue.windows.length; w++) {
      var win = venue.windows[w];
      if (opts.excludeAllDay && isAllDay(venue, win)) continue;
      if (opts.kinds && opts.kinds.indexOf(win.kind || 'happy_hour') < 0) continue;
      var intervals = resolveWindow(venue, win);
      for (var i = 0; i < intervals.length; i++) {
        var mins = minutesUntilWrapped(t, intervals[i].startAbs);
        if (today && (venue.temp_closed || win.paused) &&
            occurrenceOffOn(venue, win, addDaysYMD(today, Math.floor((t % 1440 + mins) / 1440)))) continue;
        if (best === null || mins < best.minutesFromNow) {
          best = { minutesFromNow: mins, day: intervals[i].day, start: win.start, window: win };
        }
      }
    }
    return best;
  }

  // Earliest future start across ALL venues (for the NOW-view empty state).
  // v1.13 C4: never a start on a date the venue is temporarily closed.
  function nextStartAcrossVenues(venues, dateInTz, opts) {
    opts = Object.assign({}, opts, { skipTempClosed: true });
    var best = null;
    for (var i = 0; i < venues.length; i++) {
      var ns = nextStart(venues[i], dateInTz, opts);
      if (ns && (best === null || ns.minutesFromNow < best.next.minutesFromNow)) {
        best = { venue: venues[i], next: ns };
      }
    }
    return best;
  }

  // v1.21 C2 (fix20 review): the NOW empty state names the next HAPPY HOUR, never a breakfast
  // special ("next: The Loading Dock at 7am"). `sooner` is the next lunch or special when it
  // starts before that happy hour, else null (and null with no happy hour at all). Same selection and temp-closure rules as
  // nextStartAcrossVenues; opts pass through (the page sends excludeAllDay).
  function emptyStateNext(venues, dateInTz, opts) {
    var hh = nextStartAcrossVenues(venues, dateInTz, Object.assign({}, opts, { kinds: ['happy_hour'] }));
    var other = nextStartAcrossVenues(venues, dateInTz, Object.assign({}, opts, { kinds: ['lunch', 'special'] }));
    var sooner = hh && other && other.next.minutesFromNow < hh.next.minutesFromNow ? other : null;
    return { hh: hh, sooner: sooner };
  }

  // Minutes remaining until the currently-active interval of `win` ends (null if not active now).
  function minutesUntilEnd(venue, win, dateInTz) {
    var t = minutesSinceWeekStart(dateInTz);
    var intervals = resolveWindow(venue, win);
    var best = null;
    for (var i = 0; i < intervals.length; i++) {
      var iv = intervals[i];
      var candidates = [t, t + 10080, t - 10080];
      for (var j = 0; j < candidates.length; j++) {
        var c = candidates[j];
        if (c >= iv.startAbs && c < iv.endAbs) {
          var remaining = iv.endAbs - c;
          if (best === null || remaining < best) best = remaining;
        }
      }
    }
    return best;
  }

  // Minutes until `win`'s next start (regardless of the 120-minute "soon" threshold).
  function minutesUntilNextStart(venue, win, dateInTz) {
    var t = minutesSinceWeekStart(dateInTz);
    var intervals = resolveWindow(venue, win);
    var best = null;
    for (var i = 0; i < intervals.length; i++) {
      var mins = minutesUntilWrapped(t, intervals[i].startAbs);
      if (best === null || mins < best) best = mins;
    }
    return best;
  }

  // ---- C4: all-day / not-a-real-time-bound "special" detection ----
  // v1.2 fix: BOTH rules are gated on kind === 'special'. A `happy_hour`-kind
  // window is never all-day for ranking purposes, however long its span (Blue
  // Sushi 11:00-18:30, Playdate 11:00-20:00 are real, time-bound happy hours).
  // Only a `special` window with a resolved span >= 5 hours on a day it runs
  // counts as all-day. v1.13 C2 dropped the old second rule ("starts before
  // 14:00"): it made The Loading Dock's 7-9am deal a thin all-day bar.
  function isAllDay(venue, win) {
    if (win.kind !== 'special') return false;
    var intervals = resolveWindow(venue, win);
    for (var i = 0; i < intervals.length; i++) {
      if (intervals[i].endAbs - intervals[i].startAbs >= 300) return true;
    }
    return false;
  }

  // ---- C1 (v1.2): pick the best link for "see the happy hour info" ----
  // Preference order: (1) the window's own source whose hostname matches the
  // venue's official_site hostname (the source most likely to BE the official
  // happy-hour page, not a third-party aggregator); (2) otherwise the first
  // listed source; (3) otherwise the venue's official site; (4) otherwise the
  // inKind listing. Hostname compare ignores a leading "www." so
  // "https://x.com" and "https://www.x.com/menu" still match.
  function hostnameOf(url) {
    try { return new URL(url).hostname.replace(/^www\./, ''); } catch (e) { return null; }
  }
  // v2.0 (fix27 A2): a source is a plain URL string (inKind venues, v1) or a typed
  // object {url, kind, seen, confirmed} (every non-inKind window). Read both through this.
  function sourceUrl(s) {
    return s && typeof s === 'object' ? s.url : s;
  }
  function bestSourceUrl(venue, win) {
    var sources = ((win && win.sources) || []).map(sourceUrl);
    // v2.0 B2: a non-inKind card's Deal info is the window's first venue or social source.
    if (venue && venue.inkind === false) {
      var typed = (win && win.sources) || [];
      for (var t = 0; t < typed.length; t++) {
        if (typed[t] && (typed[t].kind === 'venue' || typed[t].kind === 'social')) return typed[t].url;
      }
    }
    var officialHost = venue && venue.official_site ? hostnameOf(venue.official_site) : null;
    if (officialHost) {
      for (var i = 0; i < sources.length; i++) {
        if (hostnameOf(sources[i]) === officialHost) return sources[i];
      }
    }
    if (sources.length) return sources[0];
    if (venue && venue.official_site) return venue.official_site;
    return venue && venue.inkind_url;
  }

  // ---- C6: neighborhood nearest-centroid fallback ----
  // One centroid per hood key. v1.16: a venue's hood is set BY HAND from its street
  // address when it is added (data-src/refresh-20261023/post_20261025l.py); the
  // nearest centroid is only a fallback for a venue nobody has placed yet (it had
  // misfiled 7 venues). The 25 core entries are hoods-v2.json's centroids (the mean
  // of each hood's own venues); the suburb entries are unchanged since v1.3, except v2.10's
  // (fix38): La Vergne, Lebanon, Antioch and Hermitage are their town centers, and
  // Antioch/Hermitage (split in two) is gone.
  var NEIGHBORHOOD_CENTROIDS = [
    { name: 'Lower Broadway', lat: 36.1611, lon: -86.7772 },
    { name: 'Downtown & Printers Alley', lat: 36.1633, lon: -86.7782 },
    { name: 'SoBro', lat: 36.1577, lon: -86.7745 },
    { name: 'Rutledge Hill & Rolling Mill Hill', lat: 36.1544, lon: -86.7683 },
    { name: 'The Gulch', lat: 36.1540, lon: -86.7844 },
    { name: 'Nashville Yards & North Gulch', lat: 36.1599, lon: -86.7892 },
    { name: 'Midtown & Music Row', lat: 36.1495, lon: -86.7968 },
    { name: 'Hillsboro Village & Belmont', lat: 36.1359, lon: -86.7999 },
    { name: 'West End', lat: 36.1453, lon: -86.8199 },
    { name: 'Germantown', lat: 36.1773, lon: -86.7869 },
    { name: 'Buchanan Arts District & North Nashville', lat: 36.1780, lon: -86.8050 },
    { name: 'Dickerson Pike', lat: 36.1885, lon: -86.7730 },
    { name: 'Five Points & Main Street', lat: 36.1757, lon: -86.7567 },
    { name: 'Gallatin Avenue & Eastwood', lat: 36.1865, lon: -86.7436 },
    { name: 'Inglewood & Riverside', lat: 36.2170, lon: -86.7320 },
    { name: 'East Bank & Fesslers', lat: 36.1521, lon: -86.7422 },
    { name: '12 South', lat: 36.1266, lon: -86.7884 },
    { name: 'Wedgewood-Houston', lat: 36.1421, lon: -86.7692 },
    { name: 'Berry Hill', lat: 36.1128, lon: -86.7675 },
    { name: 'Green Hills', lat: 36.1045, lon: -86.8145 },
    { name: 'Sylvan Park', lat: 36.1475, lon: -86.8390 },
    { name: 'The Nations', lat: 36.1591, lon: -86.8486 },
    { name: 'West Nashville & White Bridge', lat: 36.1324, lon: -86.8700 },
    { name: 'Belle Meade', lat: 36.0974, lon: -86.8736 },
    { name: 'Bellevue', lat: 36.0610, lon: -86.9522 },
    { name: 'Franklin/Cool Springs', lat: 35.9300, lon: -86.8500 },
    { name: 'Brentwood', lat: 36.0331, lon: -86.7828 },
    { name: 'Murfreesboro', lat: 35.8456, lon: -86.3903 },
    { name: 'Hendersonville', lat: 36.3048, lon: -86.6200 },
    { name: 'Mt. Juliet', lat: 36.2001, lon: -86.5186 },
    { name: 'Smyrna', lat: 35.9828, lon: -86.5186 },
    { name: 'Gallatin', lat: 36.3883, lon: -86.4472 },
    { name: 'Donelson & Opry Mills', lat: 36.2034, lon: -86.6947 },
    { name: 'La Vergne', lat: 36.0156, lon: -86.5819 },
    { name: 'Lebanon', lat: 36.2081, lon: -86.2911 },
    { name: 'Antioch', lat: 36.0601, lon: -86.6722 },
    { name: 'Hermitage', lat: 36.1962, lon: -86.6225 },
  ];

  function haversineMiles(lat1, lon1, lat2, lon2) {
    var R = 3958.8;
    var toRad = function (d) { return d * Math.PI / 180; };
    var dLat = toRad(lat2 - lat1), dLon = toRad(lon2 - lon1);
    var a = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  }

  function nearestNeighborhood(lat, lon) {
    var best = null, bestDist = Infinity;
    for (var i = 0; i < NEIGHBORHOOD_CENTROIDS.length; i++) {
      var c = NEIGHBORHOOD_CENTROIDS[i];
      var d = haversineMiles(lat, lon, c.lat, c.lon);
      if (d < bestDist) { bestDist = d; best = c.name; }
    }
    return best;
  }

  // ---- ZONE model (v1.3; v1.16 hoods; v2.10 town zones): 12 zones grouping the 39 canonical hood keys ----
  // Two tiers per TJ's ruling: ZONE is the default filter/map-color granularity,
  // HOOD is the finer chip revealed on demand. Every venue's `hood` is one of the
  // keys below; `zone` is derived from it via zoneOf so the data file and this table
  // can never disagree (validateVenues checks venue.zone === zoneOf(venue.hood)).
  // v1.16 (TJ 2026-10-25, "some people would care about their neighborhood being
  // represented"): the core hoods are hoods-v2.json's, in its order.
  var ZONES = [
    { key: 'downtown', label: 'Downtown', hue: 205, hoods: ['Lower Broadway', 'Downtown & Printers Alley', 'SoBro', 'Rutledge Hill & Rolling Mill Hill'] },
    { key: 'gulch', label: 'Gulch & Midtown', hue: 275, hoods: ['The Gulch', 'Nashville Yards & North Gulch', 'Midtown & Music Row', 'Hillsboro Village & Belmont', 'West End'] },
    { key: 'north', label: 'Germantown & North', hue: 150, hoods: ['Germantown', 'Buchanan Arts District & North Nashville', 'Dickerson Pike'] },
    { key: 'east', label: 'East', hue: 340, hoods: ['Five Points & Main Street', 'Gallatin Avenue & Eastwood', 'Inglewood & Riverside', 'East Bank & Fesslers'] },
    { key: 'south', label: 'South', hue: 95, hoods: ['12 South', 'Wedgewood-Houston', 'Berry Hill', 'Green Hills'] },
    { key: 'west', label: 'West', hue: 190, hoods: ['Sylvan Park', 'The Nations', 'West Nashville & White Bridge', 'Belle Meade', 'Bellevue'] },
    { key: 'franklin', label: 'Franklin & Brentwood', hue: 235, hoods: ['Brentwood', 'Franklin/Cool Springs'] },
    // v2.10 (fix38, TJ 2026-12-05: "The ring around Nashville", "Split into town zones"): four town zones replace
    // most of `outer`. Hues 11 / 170 / 315 / 220 pass the chips' contrast bar in both themes (>= 4.72:1 ink on the
    // light fill, >= 4.33:1 fill on the page, >= 4.85:1 ink on the dark fill, the existing hues' minimums) and sit
    // at least as far from every other hue as the closest existing pair (CIELAB). Antioch/Hermitage is split by
    // street address; Donelson & Opry Mills moves with them.
    { key: 'rutherford', label: 'Murfreesboro & Smyrna', hue: 11, hoods: ['Murfreesboro', 'Smyrna', 'La Vergne'] },
    { key: 'wilson', label: 'Mt. Juliet & Lebanon', hue: 170, hoods: ['Mt. Juliet', 'Lebanon'] },
    { key: 'sumner', label: 'Hendersonville & Gallatin', hue: 315, hoods: ['Hendersonville', 'Gallatin'] },
    { key: 'southeast', label: 'Antioch, Hermitage & Donelson', hue: 220, hoods: ['Antioch', 'Hermitage', 'Donelson & Opry Mills'] },
    // What is left: inKind outliers beyond the ring, no non-inKind research.
    { key: 'outer', label: 'Outer suburbs', hue: 35, hoods: ['Dickson', 'Lewisburg'] },
  ];
  // The 6 "core" zones get a Voronoi cell on the map; "franklin", the four v2.10 town
  // zones and "outer" render as label rows under it instead (C4). This is a zone-membership choice, not a raw
  // bbox-containment test -- see CHANGELOG for why (Brentwood's centroid falls
  // just inside the stated bbox despite being a suburb by design).
  var CORE_ZONE_KEYS = ['downtown', 'gulch', 'north', 'east', 'south', 'west'];

  function hoodKeys() {
    var out = [];
    ZONES.forEach(function (z) { z.hoods.forEach(function (h) { out.push(h); }); });
    return out;
  }

  function zoneOf(hood) {
    for (var i = 0; i < ZONES.length; i++) {
      if (ZONES[i].hoods.indexOf(hood) !== -1) return ZONES[i].key;
    }
    return null;
  }

  function isCoreHood(hood) {
    return CORE_ZONE_KEYS.indexOf(zoneOf(hood)) !== -1;
  }

  // Core-metro bbox for the map (C4): chosen to hold every core hood's centroid
  // with margin. Shared by index.html (rendering) and the tests (geometry checks)
  // so the two can never drift apart.
  var CORE_MAP_BBOX = { minLat: 36.03, maxLat: 36.26, minLon: -86.97, maxLon: -86.63 };

  // One lat/lon centroid per core hood, for the Voronoi map. v1.16: every core hood
  // has its own NEIGHBORHOOD_CENTROIDS entry under the same name, so no rename table.
  function coreHoodCentroids() {
    var out = [];
    NEIGHBORHOOD_CENTROIDS.forEach(function (c) {
      if (isCoreHood(c.name)) out.push({ hood: c.name, lat: c.lat, lon: c.lon });
    });
    return out;
  }

  // ---- v1.4 C3: hand-authored zone map ----
  // v1.3 drew the map as a Voronoi partition of the 11 core-hood centroids. Those
  // centroids sit within ~1.5 mi of each other while the bbox spanned ~20 mi, so
  // the labels piled onto one spot and Belle Meade/Bellevue owned two-thirds of the
  // canvas: shards, not a city. v1.4 replaces the RENDERING with six hand-authored
  // polygons, one per core zone, drawn to enclose that zone's own venues and to
  // follow the obvious edges (the Cumberland, I-40, I-65/I-440, Charlotte Ave).
  // voronoiCells + its tests are deliberately kept: they remain the geometric
  // cross-check that the hood centroids partition sanely.
  //
  // EXTENT: the block specified lat 36.09-36.22 / lon -86.90..-86.70. Measured
  // against venues.json that is too small on the north-east: East Nashville's
  // "E+ROSE - East Nashville" is at 36.2311 and "Gregorys Coffee - Opry Mills" at
  // -86.6947, both outside it, so no East polygon inside the stated extent could
  // contain its own venues. Widened to 36.09..36.24 / -86.90..-86.69, which leaves
  // exactly the two Bellevue venues outside — the two the block already expected to
  // be off-map (represented by the West polygon's western edge + a caption).
  var MAP_EXTENT = { minLat: 36.09, maxLat: 36.24, minLon: -86.90, maxLon: -86.69 };
  var MAP_EXEMPT_HOODS = ['Bellevue'];
  var MAP_VIEW_W = 320;
  var MAP_MEAN_LAT_RAD = (MAP_EXTENT.minLat + MAP_EXTENT.maxLat) / 2 * Math.PI / 180;
  var MAP_X_SCALE = Math.cos(MAP_MEAN_LAT_RAD);
  var MAP_VIEW_H = MAP_VIEW_W *
    ((MAP_EXTENT.maxLat - MAP_EXTENT.minLat) / ((MAP_EXTENT.maxLon - MAP_EXTENT.minLon) * MAP_X_SCALE));

  // Equirectangular projection into the SVG viewBox. Shared by the renderer and by
  // the label-overlap test so the two can never measure different geometry.
  function projectToView(lat, lon) {
    var minX = MAP_EXTENT.minLon * MAP_X_SCALE, maxX = MAP_EXTENT.maxLon * MAP_X_SCALE;
    return [
      (lon * MAP_X_SCALE - minX) / (maxX - minX) * MAP_VIEW_W,
      (MAP_EXTENT.maxLat - lat) / (MAP_EXTENT.maxLat - MAP_EXTENT.minLat) * MAP_VIEW_H,
    ];
  }

  // Containment runs on raw (lon, lat). Projecting only scales x by a positive
  // constant, and that affine map preserves inside/outside, so a point is in the
  // projected polygon exactly when it is in the lat/lon one.
  function zoneContains(zoneKey, lat, lon) {
    var poly = ZONE_POLYGONS[zoneKey];
    if (!poly) return false;
    var xy = [];
    for (var i = 0; i < poly.length; i++) xy.push([poly[i][1], poly[i][0]]);
    return pointInPolygon([lon, lat], xy);
  }

  // Short names on the map: the full zone labels ("Germantown & North") are ~108px
  // wide at 6px/char on a 320-wide viewBox — a third of the map. The pills keep the
  // full label; the map gets the short one.
  var ZONE_MAP_LABELS = {
    downtown: 'Downtown', gulch: 'Gulch', north: 'Germantown',
    east: 'East', south: 'South', west: 'West',
  };
  // Approximate advance widths used by both the renderer's layout assumptions and
  // the label-overlap test (the block's "approximate 6px/char").
  var ZONE_LABEL_FONT_PX = 11, ZONE_LABEL_CHAR_W = 6;
  var ZONE_SUB_FONT_PX = 9, ZONE_SUB_LINE_GAP = 10, ZONE_SUB_CHAR_W = 5;
  // Worst case second line: "NN today" / "NN live" -> 8 characters.
  var ZONE_SUB_MAX_CHARS = 8;

  // The rendered label block for one zone, in view space: the name line plus the
  // count line beneath it. v1.5 C5 fixes a modelling bug here — the box used to be
  // sized from the NAME alone, but the count line is often the wider of the two
  // ("Gulch" measures 32.2 units, "15 today" measures 39.0), so the old box
  // understated the footprint of every short-named zone and the overlap test could
  // not see the Gulch/Downtown crowding at all.
  function zoneLabelBox(zoneKey) {
    var a = ZONE_LABEL_ANCHORS[zoneKey];
    if (!a) return null;
    var xy = projectToView(a[0], a[1]);
    var nameW = (ZONE_MAP_LABELS[zoneKey] || zoneKey).length * ZONE_LABEL_CHAR_W;
    var subW = ZONE_SUB_MAX_CHARS * ZONE_SUB_CHAR_W;
    var w = Math.max(nameW, subW);
    return {
      zone: zoneKey,
      x: xy[0] - w / 2, y: xy[1] - ZONE_LABEL_FONT_PX,
      w: w, h: ZONE_LABEL_FONT_PX + ZONE_SUB_LINE_GAP,
      nameW: nameW, subW: subW,
    };
  }

  // Signed clearance between two label blocks: positive = the gap between them on
  // whichever axis separates them; negative = they genuinely overlap (the depth of
  // the smaller overlap). Overlapping on one axis alone is fine — that is what the
  // Gulch/Downtown pair does, 0.9 units of horizontal overlap 9.7 units apart.
  function labelBlockClearance(a, b) {
    var dx = Math.max(b.x - (a.x + a.w), a.x - (b.x + b.w));
    var dy = Math.max(b.y - (a.y + a.h), a.y - (b.y + b.h));
    if (dx >= 0 || dy >= 0) return Math.max(dx, dy);
    return Math.max(dx, dy); // both negative -> real overlap, closest to 0 is the depth
  }
  function zoneLabelBoxes() {
    var out = [];
    for (var i = 0; i < CORE_ZONE_KEYS.length; i++) {
      var b = zoneLabelBox(CORE_ZONE_KEYS[i]);
      if (b) out.push(b);
    }
    return out;
  }
  function rectsIntersect(a, b) {
    return a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
  }

  // ==== BEGIN ZONE MAP DATA (v1.4 C3) ====
  // Vertices are [lat, lon]. Source: the venue coordinates in venues.json (every
  // core venue outside the two Bellevue ones must fall inside its own zone's
  // polygon — see tests/windows.test.js), snapped outward to the obvious edges:
  // the Cumberland River (downtown/north vs east), I-40 (gulch/midtown vs
  // germantown), I-65 and I-440 (the southern edge of the core), and Charlotte
  // Ave / Richland Creek (the west divide). See CHANGELOG v1.4 for the derivation.
  var ZONE_POLYGONS = {
    // Downtown/SoBro. Until v1.16 the west edge carried a notch that kept koshō and
    // The Herban Perk & Pantry in the Gulch; v1.16 filed both as SoBro (Downtown) by
    // street address, and v1.17 C4 removed the notch (its inner vertex
    // [36.1537, -86.7724], here and in gulch), so the edge runs straight again.
    downtown: [
      [36.1735, -86.7830],
      [36.1735, -86.7745],
      [36.1620, -86.7700],
      [36.1560, -86.7640],
      [36.1490, -86.7600],
      [36.1465, -86.7680],
      [36.1465, -86.7790],
      [36.1531, -86.7778],
      [36.1573, -86.7757],
      [36.1600, -86.7815],
      [36.1655, -86.7860],
    ],
    // The Gulch & Midtown. Shares Downtown's west edge vertex-for-vertex (in
    // reverse) so the two regions abut exactly, with no sliver between them.
    gulch: [
      [36.1655, -86.7860],
      [36.1600, -86.7815],
      [36.1573, -86.7757],
      [36.1531, -86.7778],
      [36.1465, -86.7790],
      [36.1450, -86.7860],
      [36.1330, -86.8000],
      [36.1500, -86.8150],
      [36.1645, -86.8150],
    ],
    // Germantown & North: I-40 at the south, the river at the east, Charlotte Ave /
    // Richland Creek (lon -86.815) at the west.
    north: [
      [36.2400, -86.8150],
      [36.2400, -86.7558],
      [36.2150, -86.7628],
      [36.1900, -86.7628],
      [36.1800, -86.7698],
      [36.1735, -86.7745],
      [36.1735, -86.7830],
      [36.1655, -86.7860],
      [36.1645, -86.8150],
    ],
    // East Nashville: everything east of the Cumberland, out to Opry Mills.
    // v1.5 C5: north of Downtown (lat >= 36.1735) the western edge is now the
    // RIVER polyline vertex-for-vertex, not a line ~0.0008 lon east of it. The
    // old offset left the river stroke drawn just inside Germantown instead of
    // on the seam (measured 1.22 view units on the 320-unit canvas, ~1.3 CSS px
    // at the 390px render). `north` and `downtown` carry the same five vertices
    // so all three regions still abut exactly, with no sliver between them.
    east: [
      [36.2400, -86.7558],
      [36.2150, -86.7628],
      [36.1900, -86.7628],
      [36.1800, -86.7698],
      [36.1735, -86.7745],
      [36.1620, -86.7700],
      [36.1560, -86.7640],
      [36.1490, -86.7600],
      [36.1300, -86.7560],
      [36.0900, -86.7430],
      [36.0900, -86.6900],
      [36.2400, -86.6900],
    ],
    // 12South, Wedgewood-Houston and Berry Hill, down past I-440 to the county line.
    south: [
      [36.1465, -86.7680],
      [36.1490, -86.7600],
      [36.1300, -86.7560],
      [36.0900, -86.7430],
      [36.0900, -86.8320],
      [36.1150, -86.8150],
      [36.1330, -86.8000],
      [36.1450, -86.7860],
      [36.1465, -86.7790],
    ],
    // Sylvan Park, Charlotte Ave and Belle Meade. Its western edge stands in for
    // Bellevue, which is off the map (see the '\u2190 Bellevue' caption).
    west: [
      [36.2400, -86.9000],
      [36.2400, -86.8150],
      [36.1645, -86.8150],
      [36.1500, -86.8150],
      [36.1330, -86.8000],
      [36.1150, -86.8150],
      [36.0900, -86.8320],
      [36.0900, -86.9000],
    ],
  };

  // Hand-set, not centroids: every one of these zones is L-shaped or wedge-shaped
  // enough that its centroid lands somewhere unhelpful.
  var ZONE_LABEL_ANCHORS = {
    downtown: [36.1610, -86.7745],
    // v1.5 C5: the Gulch block sat 2.5 view units from Downtown's name line and
    // its wider second line ("15 today") ran 0.9 units under Downtown's box.
    // Pulled west/south into the wide part of the Gulch polygon; the clearance
    // test below (labelBlockClearance) now enforces >= 4 units on every pair.
    gulch: [36.1415, -86.8075],
    north: [36.1950, -86.7900],
    east: [36.1750, -86.7150],
    south: [36.1150, -86.7800],
    west: [36.1300, -86.8600],
  };

  // The Cumberland, south -> north (the order the bank test relies on). Drawn as
  // the Downtown/Germantown vs East divider the block asked for, which puts it
  // within ~450 m of the true channel through downtown — close enough to orient
  // by, and it keeps the line and the zone seam as one edge instead of two.
  var RIVER = [
    [36.0900, -86.7420],
    [36.1180, -86.7460],
    [36.1300, -86.7570],
    [36.1490, -86.7610],
    [36.1560, -86.7650],
    [36.1620, -86.7710],
    [36.1735, -86.7745],
    [36.1800, -86.7698],
    [36.1900, -86.7628],
    [36.2150, -86.7628],
    [36.2400, -86.7558],
  ];

  // Thin grey hints only — recognisable, not surveyed.
  var INTERSTATES = {
    'I-40': [
      [36.1400, -86.9000],
      [36.1480, -86.8600],
      [36.1530, -86.8200],
      [36.1580, -86.7960],
      [36.1660, -86.7840],
      [36.1720, -86.7700],
      [36.1745, -86.7500],
      [36.1760, -86.7100],
      [36.1740, -86.6900],
    ],
    'I-65': [
      [36.0900, -86.7900],
      [36.1150, -86.7830],
      [36.1400, -86.7800],
      [36.1560, -86.7880],
      [36.1680, -86.7940],
      [36.1900, -86.7980],
      [36.2150, -86.8020],
      [36.2400, -86.8060],
    ],
    'I-24': [
      [36.2100, -86.8300],
      [36.1900, -86.8080],
      [36.1740, -86.7900],
      [36.1640, -86.7760],
      [36.1500, -86.7580],
      [36.1300, -86.7320],
      [36.1100, -86.7060],
      [36.0950, -86.6900],
    ],
  };
  // ==== END ZONE MAP DATA ====

  // ---- C2 (v1.3): pure hood-filter model ----
  // filterState = { selected: Set<hoodKey> }. An empty Set is a legitimate "none
  // selected" state -- callers must not treat it as "unset".
  function applyHoodFilter(venues, filterState) {
    var selected = filterState && filterState.selected;
    if (!selected) return venues.slice();
    return venues.filter(function (v) { return selected.has(v.hood); });
  }

  // localStorage round-trip helpers (kept pure/testable; the try/catch around the
  // actual localStorage calls lives in index.html, matching the existing
  // hhradar-priority/hhradar-gridsort pattern -- see P4).
  function serializeHoodSelection(selected) {
    return Array.from(selected);
  }
  // Unknown keys are dropped silently. An empty array is a legitimate "none
  // selected" result (returns an empty Set, not null) -- only a non-array input
  // (missing/corrupt storage) returns null so the caller can fall back to "all".
  function deserializeHoodSelection(raw, knownKeys) {
    if (!Array.isArray(raw)) return null;
    var known = {};
    knownKeys.forEach(function (k) { known[k] = true; });
    var out = new Set();
    raw.forEach(function (k) { if (known[k]) out.add(k); });
    return out;
  }

  // ---- C4 (v1.3): Voronoi partition of the core-metro bbox, for the map ----
  // Pure 2D computational geometry -- no notion of the globe. Callers project
  // lat/lon to this plane first with projectLatLon (equirectangular: cos of mean
  // latitude scales x) so distances in this space approximate ground distance
  // closely enough, over a bbox this small, for a Voronoi diagram to be a sane
  // visual approximation of "nearest neighborhood."
  function projectLatLon(lat, lon, meanLatRad) {
    return [lon * Math.cos(meanLatRad), lat];
  }

  function polygonArea(poly) {
    var sum = 0;
    for (var i = 0; i < poly.length; i++) {
      var a = poly[i], b = poly[(i + 1) % poly.length];
      sum += a[0] * b[1] - b[0] * a[1];
    }
    return Math.abs(sum) / 2;
  }

  function pointInPolygon(pt, poly) {
    var x = pt[0], y = pt[1], inside = false;
    for (var i = 0, j = poly.length - 1; i < poly.length; j = i++) {
      var xi = poly[i][0], yi = poly[i][1], xj = poly[j][0], yj = poly[j][1];
      var hit = ((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi);
      if (hit) inside = !inside;
    }
    return inside;
  }

  // Clips convex polygon `poly` to the half-plane {p : dot(p, n) <= c}
  // (Sutherland-Hodgman, one half-plane at a time).
  function clipHalfPlane(poly, n, c) {
    if (poly.length === 0) return poly;
    var out = [];
    for (var i = 0; i < poly.length; i++) {
      var curr = poly[i], prev = poly[(i - 1 + poly.length) % poly.length];
      var currDot = curr[0] * n[0] + curr[1] * n[1];
      var prevDot = prev[0] * n[0] + prev[1] * n[1];
      var currIn = currDot <= c + 1e-9;
      var prevIn = prevDot <= c + 1e-9;
      if (currIn) {
        if (!prevIn) out.push(intersectEdge(prev, curr, n, c));
        out.push(curr);
      } else if (prevIn) {
        out.push(intersectEdge(prev, curr, n, c));
      }
    }
    return out;
  }

  function intersectEdge(a, b, n, c) {
    var da = a[0] * n[0] + a[1] * n[1];
    var db = b[0] * n[0] + b[1] * n[1];
    var t = (c - da) / (db - da);
    return [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])];
  }

  // points: [{key, x, y}, ...] already projected. bbox: {minX, minY, maxX, maxY}
  // in the same projected plane. Returns [{key, polygon: [[x,y], ...]}, ...] --
  // one convex polygon per point, clipped to the bbox and to every other point's
  // perpendicular-bisector half-plane (the point's Voronoi cell inside the bbox).
  function voronoiCells(points, bbox) {
    var boxPoly = [
      [bbox.minX, bbox.minY], [bbox.maxX, bbox.minY],
      [bbox.maxX, bbox.maxY], [bbox.minX, bbox.maxY],
    ];
    return points.map(function (p) {
      var cell = boxPoly;
      points.forEach(function (q) {
        if (q === p) return;
        var n = [q.x - p.x, q.y - p.y];
        var mid = [(p.x + q.x) / 2, (p.y + q.y) / 2];
        var c = n[0] * mid[0] + n[1] * mid[1];
        cell = clipHalfPlane(cell, n, c);
      });
      return { key: p.key, polygon: cell };
    });
  }

  // ---- C5: WARN-level lint for research prose leaking into deal text ----
  // Not a schema error: validateVenues still returns [] (pass) when only lint
  // hits are present. Callers that want a hard failure pass strict:true.
  var LINT_DEAL_DESC_RE = /\b(source|sources|confirm|confirmed|likely|typo|per |verified|appears|re-check)\b/i;
  function lintDealDesc(desc) {
    var reasons = [];
    if (LINT_DEAL_DESC_RE.test(desc)) reasons.push('research-language');
    var parens = desc.match(/\(([^)]*)\)/g) || [];
    if (parens.some(function (p) { return p.length > 40; })) reasons.push('long-parenthetical');
    if (desc.length > 140) reasons.push('too-long');
    return reasons;
  }
  function lintVenues(data) {
    var warnings = [];
    (data.venues || []).forEach(function (v) {
      (v.windows || []).forEach(function (w, wi) {
        (w.deals || []).forEach(function (d, di) {
          var reasons = lintDealDesc(d.desc || '');
          if (reasons.length) {
            warnings.push(v.name + '.windows[' + wi + '].deals[' + di + ']: ' + reasons.join(',') + ': "' + d.desc + '"');
          }
        });
      });
      warnings.push.apply(warnings, lintClosedDays(v));
      warnings.push.apply(warnings, lintOutsideHours(v));
    });
    return warnings;
  }

  // ---- v1.11 C4: closed-day lint ----
  // A window on a day the venue's own hours say it is closed is either a stale deal or
  // half-copied hours (v1.10 shipped 8 venues with only their FRI/SAT hours). Warn, never
  // fail (except under --strict). Venues with no hours on file are skipped: the card
  // already says "No hours on file". The second warning is venue-level and always comes
  // with at least one of the first kind; it names the likelier cause.
  function lintClosedDays(v) {
    var out = [];
    if (!hasHours(v)) return out;
    var openDays = DAYS.filter(function (d) { return v.hours[d] && v.hours[d].length; });
    var offDays = {};
    (v.windows || []).forEach(function (w) {
      (w.days || []).forEach(function (d) {
        if (openDays.indexOf(d) !== -1) return;
        out.push(v.name + ': ' + w.kind + ' window on ' + d + ' but hours say closed');
        offDays[d] = true;
      });
    });
    var off = DAYS.filter(function (d) { return offDays[d]; });
    if (openDays.length <= 2 && off.length) {
      out.push(v.name + ': hours on file for only ' + openDays.join('/') + ' but a window on ' +
        off.join('/') + ' (hours may be incomplete)');
    }
    return out;
  }

  function daysBetween(a, b) {
    // a, b: {year, month, day} plain calendar dates (no time-of-day component).
    var da = Date.UTC(a.year, a.month - 1, a.day);
    var db = Date.UTC(b.year, b.month - 1, b.day);
    return Math.round((db - da) / 86400000);
  }

  function isStale(lastVerified, todayDate) {
    if (!lastVerified) return true;
    var parts = lastVerified.split('-').map(Number);
    var lv = { year: parts[0], month: parts[1], day: parts[2] };
    return daysBetween(lv, todayDate) > 60;
  }

  function isUnverified(win) {
    return win.confidence === 'low';
  }

  // ---- v2.7 C2: why a "Verify before you go" badge fired ----
  // QA fix34 #9: the badge said nothing on the card face. Returns:
  //   badge:  the badge shows
  //   reason: the one line under the badges, or '' (an hours caveat alone has its own sentence)
  //   posted: the line for a week-specific post that still holds (TJ: "Drop badge for this week")
  //   noteIsReason: the window's reader note says the same thing, so the card drops the note
  var MONTHS_SHORT = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function shortDate(ymd, today) {
    var p = String(ymd).split('-').map(Number);
    var s = MONTHS_SHORT[p[1] - 1] + ' ' + p[2];
    return today && today.year === p[0] ? s : s + ', ' + p[0];
  }
  // "Nov 3–9", "Nov 30–Dec 6".
  function postedRangeLabel(pw) {
    var a = pw.from.split('-').map(Number), b = pw.to.split('-').map(Number);
    return MONTHS_SHORT[a[1] - 1] + ' ' + a[2] + '–' + (a[1] === b[1] ? '' : MONTHS_SHORT[b[1] - 1] + ' ') + b[2];
  }
  var GUIDE_NOTE_RE = /^(?:Deals|Happy hour) as listed by (.+?), confirmed (\d{4}-\d{2}-\d{2})\b/;
  function guideOnlyReason(win, today) {
    var src = win.sources || [];
    var allGuide = src.length > 0 && src.every(function (s) { return s && s.kind === 'guide'; });
    if (!allGuide) return '';
    var m = GUIDE_NOTE_RE.exec(win.notes || '');
    var host = hostnameOf(src[0].url);
    var name = m ? m[1] : (host || 'a guide');
    var date = m ? m[2] : src[0].confirmed;
    return 'From ' + name + (date ? ', confirmed ' + shortDate(date, today) : '');
  }
  function lastCheckedLine(win, today) {
    return win.last_verified ? 'Last checked ' + shortDate(win.last_verified, today) : 'No recent check on record';
  }
  function verifyInfo(venue, win, today) {
    var out = { badge: false, reason: '', posted: '', noteIsReason: false };
    var pw = win.posted_week, ymd = ymdOf(today);
    if (pw && ymd) {
      if (ymd >= pw.from && ymd <= pw.to) {
        out.posted = 'Posted for the week of ' + postedRangeLabel(pw);
        out.badge = hasHoursCaveat(venue, win);
        return out;
      }
      out.badge = true;
      out.reason = (ymd > pw.to ? 'Posted schedule was for ' : 'Posted schedule is for ') + postedRangeLabel(pw);
      return out;
    }
    var low = isUnverified(win), stale = isStale(win.last_verified, today);
    out.badge = low || stale || hasHoursCaveat(venue, win);
    if (!low && !stale) return out;
    if (low && win.verify_reason) out.reason = win.verify_reason;
    else if (low && guideOnlyReason(win, today)) {
      out.reason = guideOnlyReason(win, today);
      // The guide sentence is now the reason line; whatever the note says beyond it stays.
      var rest = (win.notes || '').replace(/^Deals as listed by .+?, confirmed \d{4}-\d{2}-\d{2}\. Check with the venue\.\s*/, '');
      if (rest !== (win.notes || '')) { out.noteIsReason = !rest; if (rest) out.noteRest = rest; }
    } else if (low && typeof win.research_notes === 'string' && win.notes) {
      out.reason = win.notes; // reader text since v1.12, already the window's own reason
      out.noteIsReason = true;
    } else out.reason = lastCheckedLine(win, today);
    return out;
  }

  function windowWarnings(venue, win) {
    var intervals = resolveWindow(venue, win);
    var set = {};
    for (var i = 0; i < intervals.length; i++) {
      for (var j = 0; j < intervals[i].warnings.length; j++) set[intervals[i].warnings[j]] = true;
    }
    return Object.keys(set);
  }

  function windowHasFood(win) {
    for (var i = 0; i < win.deals.length; i++) {
      if (win.deals[i].type === 'food') return true;
    }
    return false;
  }

  function windowHasDrink(win) {
    for (var i = 0; i < win.deals.length; i++) {
      if (win.deals[i].type === 'drink') return true;
    }
    return false;
  }

  // ---- v1.5 C4: day coverage, the three numbers under the Day Grid ----
  // A venue "has something on DAY" iff at least one of its windows resolves to an
  // interval that STARTS on DAY (the same rule the grid itself uses to decide
  // whether to draw a row — see index.html#dayIntervalsForVenue), so the count and
  // the rows on screen can never disagree.
  function hasIntervalOn(venue, day) {
    for (var i = 0; i < venue.windows.length; i++) {
      var win = venue.windows[i];
      if (win.days.indexOf(day) === -1) continue;
      var ivs = resolveWindow(venue, win);
      for (var j = 0; j < ivs.length; j++) {
        if (ivs[j].day === day) return true;
      }
    }
    return false;
  }

  // Splits `venues` (already zone-filtered by the caller) into the three groups the
  // v1.5 grid footer names. They partition the list exactly: onDay + otherDays +
  // none === venues.length, for every day. The old footer collapsed the last two
  // into one "N venues have nothing on DAY" number, which is what made the outside
  // reader read it as "nothing is ever available" (see CHANGELOG v1.5).
  //
  // v1.10 C3: schema 2 splits the old `none` in two. `windows: []` with
  // verified_no_hh true is "checked, no happy hour" (none); with it false it is
  // "happy hour not checked yet" (unchecked, listed in uncheckedList) and must not
  // be counted as a verified no. The four groups still partition the list.
  // v2.7 C5: with `now` given, a venue temporarily closed on the date this weekday stands
  // for leaves onDay and is counted in `closed`; its row stays, labelled. Five groups then.
  function dayCoverageCounts(venues, day, now) {
    var onDay = 0, none = 0, closed = 0, otherList = [], uncheckedList = [];
    for (var i = 0; i < venues.length; i++) {
      var v = venues[i];
      if (!v.windows || v.windows.length === 0) {
        if (v.verified_no_hh === false) uncheckedList.push(v); else none++;
        continue;
      }
      if (hasIntervalOn(v, day)) {
        if (now && dayOff(v, now, day)) closed++; else onDay++; // v2.13: closed, or every window paused
        continue;
      }
      var nextDay = null;
      for (var k = 1; k <= 7; k++) {
        var d = DAYS[(DAY_INDEX[day] + k) % 7];
        if (hasIntervalOn(v, d)) { nextDay = d; break; }
      }
      otherList.push({ venue: v, nextDay: nextDay });
    }
    return {
      total: venues.length,
      onDay: onDay,
      otherDays: otherList.length,
      none: none,
      closed: closed,
      unchecked: uncheckedList.length,
      otherList: otherList,
      uncheckedList: uncheckedList,
    };
  }

  // ---- v1.10 C2: the venue's own opening hours ----
  // `hours[D]` is a list of [open, close] ranges for calendar day D, venue tz. Same
  // rule as `end: "close"`: a close <= its open is on D+1, so a range that started
  // yesterday and runs past midnight is open now. Days absent = closed that day;
  // an empty `hours` object = nothing on file.
  function hasHours(venue) {
    var h = venue && venue.hours;
    if (!h) return false;
    for (var k in h) if (h[k] && h[k].length) return true;
    return false;
  }

  function hmOf(mins) {
    var m = ((mins % 1440) + 1440) % 1440;
    var hh = Math.floor(m / 60), mm = m % 60;
    return (hh < 10 ? '0' : '') + hh + ':' + (mm < 10 ? '0' : '') + mm;
  }

  // Ranges of calendar day `day`, as [start, end) minutes relative to `offset`
  // (0 = that day's midnight), sorted by start.
  function dayRanges(venue, day, offset) {
    var out = [];
    var ranges = (venue.hours && venue.hours[day]) || [];
    for (var i = 0; i < ranges.length; i++) {
      var s = parseHM(ranges[i][0]), e = parseHM(ranges[i][1]);
      if (e <= s) e += 1440;
      out.push({ start: offset + s, end: offset + e });
    }
    out.sort(function (a, b) { return a.start - b.start; });
    return out;
  }

  // hoursStatus(venue, nowChicago) -> { state, closes?, opens?, closedFrom? }, times "HH:MM".
  //   open                — inside a range now; `closes` is when it ends (ranges that
  //                         touch or overlap are one stretch, so back-to-back lunch and
  //                         dinner do not read as a close at 3pm)
  //   closed-between      — closed now between two of today's ranges; `closedFrom` is
  //                         when the earlier one ended, `opens` when the next starts
  //   closed-opens-later  — today's first range has not started; `opens`
  //   closed-today        — no ranges at all today
  //   closed-for-the-day  — every one of today's ranges is over
  //   no-hours            — nothing on file for any day
  //   temp-closed         — v1.12: today is inside a `temp_closed` range; `until` is the
  //                         reopening date (the day after `to`), `untilDay` its weekday,
  //                         `note` the range's note. Wins over every other state.
  // Yesterday's, `day`'s and tomorrow's ranges on one axis (0 = `day`'s midnight), with
  // ranges that touch or overlap merged into one stretch. Shared by hoursStatus and
  // openBands so the card line and the grid band can never disagree.
  function mergedRangesAround(venue, day) {
    var di = DAY_INDEX[day];
    var all = dayRanges(venue, DAYS[(di + 6) % 7], -1440)
      .concat(dayRanges(venue, day, 0), dayRanges(venue, DAYS[(di + 1) % 7], 1440));
    all.sort(function (a, b) { return a.start - b.start; });
    var merged = [];
    for (var i = 0; i < all.length; i++) {
      var last = merged[merged.length - 1];
      if (last && all[i].start <= last.end) last.end = Math.max(last.end, all[i].end);
      else merged.push({ start: all[i].start, end: all[i].end });
    }
    return merged;
  }

  function hoursStatus(venue, nowChicago) {
    var tc = tempClosureOn(venue, ymdOf(nowChicago));
    if (tc && !tc.to) return { state: 'temp-closed', until: null, untilDay: null, note: tc.note || '' }; // v2.7 C5
    if (tc) return { state: 'temp-closed', until: addDaysYMD(tc.to, 1), untilDay: weekdayOfYMD(addDaysYMD(tc.to, 1)), note: tc.note || '' };
    if (!hasHours(venue)) return { state: 'no-hours' };
    var t = nowChicago.hour * 60 + nowChicago.minute;
    var today = dayRanges(venue, nowChicago.dayOfWeek, 0);
    var merged = mergedRangesAround(venue, nowChicago.dayOfWeek);
    for (var j = 0; j < merged.length; j++) {
      if (t >= merged[j].start && t < merged[j].end) return { state: 'open', closes: hmOf(merged[j].end) };
    }
    if (!today.length) return { state: 'closed-today' };
    var prevEnd = null;
    for (var k = 0; k < today.length; k++) {
      if (today[k].start > t) {
        return prevEnd === null
          ? { state: 'closed-opens-later', opens: hmOf(today[k].start) }
          : { state: 'closed-between', closedFrom: hmOf(prevEnd), opens: hmOf(today[k].start) };
      }
      prevEnd = prevEnd === null ? today[k].end : Math.max(prevEnd, today[k].end);
    }
    return { state: 'closed-for-the-day' };
  }

  // v1.11 C3: openBands(venue, day, axisStart, axisEnd) -> the Day Grid's open-hours
  // bands for `day`, as [{start, end}] minutes from `day`'s midnight, clipped to
  // [axisStart, axisEnd). A range past midnight runs to its real close (then clips);
  // yesterday's late range and tomorrow's early one count where they reach the axis;
  // back-to-back ranges are one band, so only a real closed gap shows as a gap.
  // null = no hours on file (no band); [] = closed for the whole axis.
  function openBands(venue, day, axisStart, axisEnd) {
    if (!hasHours(venue)) return null;
    var out = [];
    mergedRangesAround(venue, day).forEach(function (r) {
      var s = Math.max(r.start, axisStart), e = Math.min(r.end, axisEnd);
      if (e > s) out.push({ start: s, end: e });
    });
    return out;
  }

  // weekHours(venue) -> [{day, ranges: [["HH:MM","HH:MM"], ...]}] for MON..SUN, each
  // day's ranges sorted by open time; [] = closed. null when nothing is on file.
  function weekHours(venue) {
    if (!hasHours(venue)) return null;
    return DAYS.map(function (d) {
      var ranges = ((venue.hours && venue.hours[d]) || []).slice().sort(function (a, b) {
        return parseHM(a[0]) - parseHM(b[0]);
      });
      return { day: d, ranges: ranges.map(function (r) { return [r[0], r[1]]; }) };
    });
  }

  // ---- v1.12 C3: temporary closures ----
  // `temp_closed: [{from, to, note, source}]`, dates "YYYY-MM-DD" in the venue's tz,
  // both ends inclusive. The windows stay in the data (they are the venue's real
  // deals); on a closed date they are simply not on. A range in the past never matches.
  function ymdOf(d) {
    if (!d || typeof d.year !== 'number') return null;
    return d.year + '-' + (d.month < 10 ? '0' : '') + d.month + '-' + (d.day < 10 ? '0' : '') + d.day;
  }
  function addDaysYMD(ymd, n) {
    var p = ymd.split('-').map(Number);
    var t = new Date(Date.UTC(p[0], p[1] - 1, p[2] + n));
    return ymdOf({ year: t.getUTCFullYear(), month: t.getUTCMonth() + 1, day: t.getUTCDate() });
  }
  function weekdayOfYMD(ymd) {
    var p = ymd.split('-').map(Number);
    return DAYS[(new Date(Date.UTC(p[0], p[1] - 1, p[2])).getUTCDay() + 6) % 7];
  }
  function tempClosureOn(venue, ymd) {
    var list = venue && venue.temp_closed;
    if (!ymd || !Array.isArray(list)) return null;
    for (var i = 0; i < list.length; i++) {
      // v2.7 C5: no `to` = open-ended (no posted reopening date).
      if (list[i] && list[i].from <= ymd && (!list[i].to || ymd <= list[i].to)) return list[i];
    }
    return null;
  }
  // The calendar date of weekday `day` nearest `now`: dir -1 = today or the most recent
  // one (the day a running window started on), +1 = today or the next one (the day an
  // upcoming window starts on, and the date a Day Grid weekday stands for).
  function dateOfDay(now, day, dir) {
    var today = ymdOf(now);
    if (!today) return null;
    var a = DAY_INDEX[now.dayOfWeek], b = DAY_INDEX[day];
    return addDaysYMD(today, dir < 0 ? -((a - b + 7) % 7) : (b - a + 7) % 7);
  }
  function tempClosedFor(venue, now, day, dir) {
    return !!tempClosureOn(venue, dateOfDay(now, day, dir));
  }
  // The occurrence a NOW card is about (running, else next) falls on a closed date.
  function windowTempClosedNow(venue, win, now) {
    if (!venue || !(venue.temp_closed || (win && win.paused))) return false;
    var iv = activeOrNextInterval(venue, win, now);
    if (!iv) return false;
    return occurrenceOff(venue, win, now, iv.day, isActive(venue, win, now) ? -1 : 1);
  }

  // ---- v2.13 (fix41 C5): paused dates and the card's holiday line ----
  // `paused: [{date, source, note?}]` on a window: the venue is open that date but this
  // window is not on (a posted holiday pause). The date is the day the window starts on.
  function pausedOn(win, ymd) {
    var list = win && win.paused;
    if (!ymd || !Array.isArray(list)) return null;
    for (var i = 0; i < list.length; i++) if (list[i] && list[i].date === ymd) return list[i];
    return null;
  }
  function occurrenceOffOn(venue, win, ymd) { return !!(tempClosureOn(venue, ymd) || pausedOn(win, ymd)); }
  function occurrenceOff(venue, win, now, day, dir) { return occurrenceOffOn(venue, win, dateOfDay(now, day, dir)); }
  // The Day Grid row's state on the date `day` stands for: 'closed' (the venue), 'paused'
  // (open, but every window that day is paused), or ''.
  function dayOff(venue, now, day) {
    var ymd = dateOfDay(now, day, 1);
    if (tempClosureOn(venue, ymd)) return 'closed';
    var wins = (venue.windows || []).filter(function (w) { return w.days.indexOf(day) !== -1; });
    return wins.length && wins.every(function (w) { return pausedOn(w, ymd); }) ? 'paused' : '';
  }
  var MONTH_ABBR = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  // [{from, to}] -> "Dec 24–25, Dec 31–Jan 1": touching ranges join, order by date.
  function fmtDateRanges(ranges) {
    var merged = [];
    ranges.slice().sort(function (a, b) { return a.from < b.from ? -1 : (a.from > b.from ? 1 : 0); }).forEach(function (r) {
      var last = merged[merged.length - 1];
      if (last && r.from <= addDaysYMD(last.to, 1)) { if (r.to > last.to) last.to = r.to; }
      else merged.push({ from: r.from, to: r.to });
    });
    function md(ymd) { var p = ymd.split('-').map(Number); return MONTH_ABBR[p[1] - 1] + ' ' + p[2]; }
    return merged.map(function (r) {
      if (r.from === r.to) return md(r.from);
      return md(r.from) + '\u2013' + (r.from.slice(0, 7) === r.to.slice(0, 7) ? String(Number(r.to.slice(8))) : md(r.to));
    }).join(', ');
  }
  // "Closed Dec 24–25" / "No happy hour Dec 31": dated closures and pauses that end today or
  // later and start within two weeks. Open-ended closures have their own hours line.
  var OFF_DATES_AHEAD = 14;
  function offDatesLine(venue, win, now) {
    var today = ymdOf(now);
    if (!today) return '';
    var last = addDaysYMD(today, OFF_DATES_AHEAD);
    function near(r) { return r && r.from && r.to && r.to >= today && r.from <= last; }
    var closed = ((venue && venue.temp_closed) || []).filter(near);
    var paused = ((win && win.paused) || []).map(function (p) { return { from: p.date, to: p.date }; }).filter(near)
      .filter(function (r) { return !tempClosureOn(venue, r.from); });
    var noun = win && win.kind === 'lunch' ? 'lunch special' : (win && win.kind === 'special' ? 'special' : 'happy hour');
    var out = [];
    if (closed.length) out.push('Closed ' + fmtDateRanges(closed));
    if (paused.length) out.push('No ' + noun + ' ' + fmtDateRanges(paused));
    return out.join(' \u00b7 ');
  }

  // ---- v2.13 (fix41 C6): the holiday note ----
  // One line at the top of NOW and the Day Grid, both dates inclusive, by the page clock.
  var HOLIDAY_NOTE = {
    from: '2026-12-23', to: '2027-01-02',
    text: 'Holiday weeks: many happy hours pause Dec 24\u201325 and Dec 31\u2013Jan 1. Check before you go.',
  };
  function holidayNote(now) {
    var today = ymdOf(now);
    return today && today >= HOLIDAY_NOTE.from && today <= HOLIDAY_NOTE.to ? HOLIDAY_NOTE.text : '';
  }

  // ---- v1.12 C4: deals outside posted hours ----
  // A window interval on day D that is not wholly inside ONE of the merged open stretches
  // hoursStatus/openBands use (so back-to-back ranges count as one). Only days the venue
  // is open: a window on a closed day is the "Hours conflict" case, not this one. No
  // hours on file = nothing to compare against = []. Returns the flagged days, week order.
  function outsideHoursDays(venue, win) {
    if (!hasHours(venue)) return [];
    var out = [];
    resolveWindow(venue, win).forEach(function (iv) {
      var d = iv.day;
      if (!(venue.hours[d] && venue.hours[d].length)) return;
      var base = DAY_INDEX[d] * 1440;
      var s = iv.startAbs - base, e = iv.endAbs - base;
      var inside = mergedRangesAround(venue, d).some(function (r) { return r.start <= s && e <= r.end; });
      if (!inside && out.indexOf(d) === -1) out.push(d);
    });
    return out;
  }
  function lintOutsideHours(v) {
    var out = [];
    (v.windows || []).forEach(function (w) {
      var days = outsideHoursDays(v, w);
      if (!days.length) return;
      out.push(v.name + ': ' + w.kind + ' window ' + w.start + '–' + w.end + ' outside posted hours on ' + days.join('/'));
    });
    return out;
  }

  // ---- v1.12 C5: the Day Grid's left edge ----
  // starts: minutes-from-midnight at which the shown rows' windows start on the day.
  // Anything before 11am pulls the axis back to that hour (rounded down), never past 6am.
  var GRID_DEFAULT_START = 11 * 60, GRID_EARLIEST_START = 6 * 60;
  function gridAxisStart(starts) {
    var axis = GRID_DEFAULT_START;
    (starts || []).forEach(function (m) {
      if (typeof m !== 'number' || m >= axis) return;
      axis = Math.max(GRID_EARLIEST_START, Math.floor(m / 60) * 60);
    });
    return axis;
  }

  // v1.13 C3: the starts gridAxisStart is given. rows: [{venue, items: [{win, startAbs}],
  // closed}] for one day; only windows drawn as normal blocks count (not all-day, not a
  // temp-closed row), so Two Hands' all-day 8am specials no longer pull the axis back.
  function gridBlockStarts(rows, dayBase) {
    var starts = [];
    (rows || []).forEach(function (r) {
      if (r.closed) return;
      r.items.forEach(function (it) {
        if (!isAllDay(r.venue, it.win)) starts.push(it.startAbs - dayBase);
      });
    });
    return starts;
  }

  // v2.7 C3: a window that starts left of the axis (Two Hands' 8am on a 10am axis) names its
  // start at the edge. '' when it starts on the axis. `start` is the window's own "HH:MM".
  function gridEdgeLabel(startMin, axisStart, start) {
    return startMin < axisStart ? '◂ ' + fmtHM(start) : '';
  }

  // ---- v1.13 C1: the tip card (TJ's Venmo, set 2026-10-23) ----
  // v1.14 C4: the heading is "Enjoying the radar?" (TJ, 2026-10-25: a reader tips after
  // using it for a bit).
  // Empty url = '' (nothing in the DOM). v1.17 C3 (TJ, 2026-10-25: "one QR code - dont
  // hide"): no QR on any platform; the referral card's is the page's only one.
  // The handle shown is the url's last path segment ("https://venmo.com/u/Tjwhite-" ->
  // "@Tjwhite-"; the trailing hyphen is part of the username).
  function tipSectionHtml(url) {
    if (!url) return '';
    var handle = '@' + String(url).replace(/[?#].*$/, '').replace(/\/+$/, '').split('/').pop();
    return '<div class="fb-wrap"><section class="referral" id="tip" aria-labelledby="tip-h">' +
      '<div class="ref-text"><h2 id="tip-h">Enjoying the radar?</h2>' +
      '<p>Tip on Venmo: <a href="' + escapeHtml(url) + '" target="_blank" rel="noopener">' + escapeHtml(handle) + '</a></p></div>' +
      '</section></div>';
  }

  // ---- v1.14 C2: the referral bar's dismissal ----
  // storage is window.localStorage or null (reading window.localStorage itself throws
  // when site data is blocked). Every access is guarded: a storage that throws reads as
  // "not dismissed", so the bar just shows again next visit, and a failed write is false.
  var REFBAR_KEY = 'hhradar-refbar-dismissed';
  function refBarDismissed(storage) {
    try { return !!storage && storage.getItem(REFBAR_KEY) !== null; } catch (e) { return false; }
  }
  function dismissRefBar(storage) {
    try {
      if (!storage) return false;
      storage.setItem(REFBAR_KEY, '1');
      return true;
    } catch (e) { return false; }
  }

  // ---- v1.12 C2: the price a deal line shows, or null ----
  // TJ, 2026-10-23: "the formatting seems redundant". 76 deals repeated their price in
  // the text ("$2 off draft beer & wine — -$2"). The price is dropped when the text
  // already says it: every number in it appears in the text, or (for a price with no
  // number) the price itself does, ignoring case and spacing. A leading minus is a
  // discount: "-$2" reads "$2 off".
  function numbersIn(text) {
    return (String(text).match(/\d+(?:\.\d+)?/g) || []).map(parseFloat);
  }
  function dealPriceLabel(deal) {
    var price = deal && deal.price != null ? String(deal.price).trim() : '';
    if (!price) return null;
    // fix28: v2 zone data stores a plain price as a number (6), v1 data as text ('$6').
    if (typeof deal.price === 'number') price = '$' + (deal.price % 1 ? deal.price.toFixed(2) : String(deal.price));
    var desc = String(deal.desc || '');
    var nums = numbersIn(price);
    if (nums.length) {
      var have = numbersIn(desc);
      if (nums.every(function (n) { return have.indexOf(n) !== -1; })) return null;
    }
    var squash = function (t) { return t.toLowerCase().replace(/\s+/g, ''); };
    if (squash(desc).indexOf(squash(price)) !== -1) return null;
    var m = price.match(/^[-−–]\s*(.+)$/);
    return m ? m[1] + ' off' : price;
  }

  // ---- v1.12 C8: day lists as ranges ----
  // MON..SAT -> "Mon–Sat"; MON,WED,THU,FRI -> "Mon, Wed–Fri"; all seven -> "Daily".
  // A run of two stays a pair ("Sat, Sun"). Week order, Monday first, no wrap.
  function formatDays(days) {
    var idx = DAYS.filter(function (d) { return (days || []).indexOf(d) !== -1; }).map(function (d) { return DAY_INDEX[d]; });
    if (idx.length === 7) return 'Daily';
    var parts = [];
    for (var i = 0; i < idx.length; ) {
      var j = i;
      while (j + 1 < idx.length && idx[j + 1] === idx[j] + 1) j++;
      var a = DAY_SHORT[DAYS[idx[i]]], b = DAY_SHORT[DAYS[idx[j]]];
      if (j - i >= 2) parts.push(a + '–' + b);
      else if (j === i + 1) parts.push(a, b);
      else parts.push(a);
      i = j + 1;
    }
    return parts.join(', ');
  }

  // ---- v2.4 (fix31): the grid note's counts agree with their verb ----
  // "1 has them other days", "2 have them other days" (the fix30 note read "1 have them other days").
  function countVerb(n) { return n === 1 ? 'has' : 'have'; }

  // ---- v1.18 C2: a venue's whole schedule, for the grid's "other days" list ----
  // "16:00" -> "4pm", "17:30" -> "5:30pm". The page's time style (moved here from index.html).
  function fmtHM(hm) {
    var parts = hm.split(':'), h = parseInt(parts[0], 10), m = parts[1];
    var ap = h >= 12 ? 'pm' : 'am';
    var h12 = h % 12; if (h12 === 0) h12 = 12;
    return h12 + (m === '00' ? '' : ':' + m) + ap;
  }
  // "2:30–5pm", "11am–2:30pm": the first time drops its am/pm when both share it.
  // v1.22 C4: not when the range runs past midnight: 11:00–02:00 is "11am–2am", never "11–2am".
  function fmtRangeHM(a, b) {
    var x = fmtHM(a), y = fmtHM(b);
    if (x.slice(-2) === y.slice(-2) && parseHM(b) > parseHM(a)) x = x.slice(0, -2);
    return x + '–' + y;
  }
  // "Mon–Sat 11am–2:30pm", "Mon, Wed–Fri 3–6pm", "Daily 4pm–close". v1.20 C3: given the
  // venue, a "close" end is resolved (windowTimeLabel): "Tue 5–8:30pm", "Sat, Sun 11am until close".
  function windowWhenLabel(win, venue) {
    var when = venue ? windowTimeLabel(venue, win)
      : (win.end === 'close' ? fmtHM(win.start) + '–close' : fmtRangeHM(win.start, win.end));
    return formatDays(win.days) + ' ' + when;
  }
  // One entry per window, happy hours first, then specials, then lunch (each kept in
  // file order): [{text: "Mon–Fri 4–6pm", kind: "happy_hour"}, ...]. An exact repeat
  // (same kind and label) is shown once.
  function venueScheduleParts(venue) {
    var order = { happy_hour: 0, special: 1, lunch: 2 };
    var wins = ((venue && venue.windows) || []).map(function (w, i) { return { w: w, i: i }; });
    wins.sort(function (a, b) {
      var ka = order[a.w.kind] == null ? 3 : order[a.w.kind], kb = order[b.w.kind] == null ? 3 : order[b.w.kind];
      return ka - kb || a.i - b.i;
    });
    var seen = {}, out = [];
    wins.forEach(function (x) {
      var part = { text: windowWhenLabel(x.w, venue), kind: x.w.kind || 'happy_hour' };
      var key = part.kind + '|' + part.text;
      if (seen[key]) return;
      seen[key] = true;
      out.push(part);
    });
    return out;
  }

  // ---- v1.20 C3: a window that ends at "close" ----
  // The close the grid draws for `day` (resolveWindow), as "HH:MM", or null when the
  // hours give none for that day (the 23:59 fallback).
  function closeHMOn(venue, win, day) {
    var ivs = resolveWindow(venue, win);
    for (var i = 0; i < ivs.length; i++) {
      if (ivs[i].day !== day) continue;
      if (ivs[i].warnings.indexOf('missing-hours-fallback-2359') !== -1) return null;
      return hmOf(ivs[i].endAbs);
    }
    return null;
  }
  // The window's times: "4–6pm"; a "close" end as the real time when every day the
  // window runs (or just `day`, when given) closes at the same time ("5–8:30pm",
  // "9pm–2am"); otherwise "11am until close", never an invented time.
  function windowTimeLabel(venue, win, day) {
    if (win.end !== 'close') return fmtRangeHM(win.start, win.end);
    var days = day ? [day] : win.days;
    var closes = days.map(function (d) { return closeHMOn(venue, win, d); });
    var same = closes.length > 0 && closes.every(function (c) { return c !== null && c === closes[0]; });
    return same ? fmtRangeHM(win.start, closes[0]) : fmtHM(win.start) + ' until close';
  }
  // The grid block's label: the same times without am/pm ("4:30–6:30", "11–2").
  function compactRangeHM(a, b) {
    return fmtHM(a).replace(/[ap]m$/, '') + '–' + fmtHM(b).replace(/[ap]m$/, '');
  }

  // ---- v1.20 C2: one line per deal window ----
  // TJ, 2026-10-25 05:08: "it should be just as clear on the description as it is on the
  // grid what the times are." Every card prints this directly above the window's deals:
  // "Happy hour · Mon–Fri 4–6pm · bar only", "Lunch special · Tue–Fri 11am–2pm · dine-in only".
  var KIND_LABEL = { happy_hour: 'Happy hour', special: 'Special', lunch: 'Lunch special' };
  function windowLine(venue, win) {
    // v1.24 C1: all-day specials sit in "Live now" with everything else, so the card says it.
    var kind = isAllDay(venue, win) ? 'All-day special' : (KIND_LABEL[win.kind] || KIND_LABEL.happy_hour);
    var bits = [kind, windowWhenLabel(win, venue)];
    if (win.area) bits.push(win.area);
    return bits.join(' · ');
  }

  // ---- v1.24 C2 (TJ 14:14): plain words about the hours, no red ----
  // TJ: "the red is very much looking like an error ... what would that mean hours conflict
  // outside posted hours - I'm not sure people would understand." The four red badges are
  // gone; a window whose deal the posted hours don't back up gets "Verify before you go"
  // (hasHoursCaveat) and one plain sentence built from the data (hoursCaveat).
  var CAVEAT_KIND = { happy_hour: 'happy hour', special: 'special', lunch: 'lunch deal' };
  function hasHoursCaveat(venue, win) {
    return hoursCaveat(venue, win) !== '';
  }
  // '' when the posted hours cover the deal on every one of its days.
  //   "We don't have this venue's hours. Call ahead."
  //   "Heads up: posted hours say closed on Mon. Call ahead."
  //   "Heads up: posted hours on Mon are 11am–4:30pm, which don't cover this happy hour. Call ahead."
  //   "Heads up: posted hours say closed on Mon, and on Tue–Fri don't fully cover this happy hour. Call ahead."
  // "Closing time isn't posted." joins when the deal runs "until close" on a day with no
  // posted hours (the card's end time is then a stand-in). Days are grouped with formatDays;
  // outside days with the same hours share a group, and past two groups the hours are left
  // to the card's week list.
  function hoursCaveat(venue, win) {
    if (!win || !win.days || !win.days.length) return '';
    if (!hasHours(venue)) return 'We don’t have this venue’s hours. Call ahead.';
    var closed = DAYS.filter(function (d) {
      return win.days.indexOf(d) !== -1 && !(venue.hours[d] && venue.hours[d].length);
    });
    var outside = outsideHoursDays(venue, win);
    if (!closed.length && !outside.length) return '';
    var kind = CAVEAT_KIND[win.kind] || CAVEAT_KIND.happy_hour;
    var groups = [];
    outside.forEach(function (d) {
      var txt = weekHours(venue).filter(function (w) { return w.day === d; })[0].ranges
        .map(function (r) { return fmtRangeHM(r[0], r[1]); }).join(', ');
      var g = groups.filter(function (x) { return x.txt === txt; })[0];
      if (g) g.days.push(d); else groups.push({ txt: txt, days: [d] });
    });
    var outsidePart = '';
    if (groups.length === 1 || groups.length === 2) {
      outsidePart = groups.map(function (g, i) {
        return 'on ' + formatDays(g.days) + (i === 0 ? ' are ' : ' ') + g.txt;
      }).join(' and ') + ', which don’t cover this ' + kind;
    } else if (groups.length) {
      outsidePart = 'on ' + formatDays(outside) + ' don’t fully cover this ' + kind;
    }
    var parts = [];
    if (closed.length) parts.push('say closed on ' + formatDays(closed));
    if (outsidePart) parts.push(outsidePart);
    var out = 'Heads up: posted hours ' + parts.join(', and ') + '.';
    if (win.end === 'close' && closed.length) out += ' Closing time isn’t posted.';
    return out + ' Call ahead.';
  }

  // ---- v1.24 C1 (TJ 14:14): one live list ----
  // TJ: "i selected downtown and its says live Now (1), .. starting sooon others then two that
  // are all day those conflicting and confusing". All-day windows are filed like any other:
  // live -> live, starting within 2 hours -> soon. This one function feeds the "Live now (N)"
  // heading, the Where sheet's "Show N live now" and the zone/hood counts (liveCountsByHood),
  // so the three can't disagree. Entries are cards: one per window, not per venue.
  function nowEntries(venues, dateInTz) {
    var live = [], soon = [];
    (venues || []).forEach(function (venue) {
      (venue.windows || []).forEach(function (win) {
        if (windowTempClosedNow(venue, win, dateInTz)) return; // v1.12 C3: closed that date
        if (isActive(venue, win, dateInTz)) {
          live.push({ venue: venue, window: win, status: 'active' });
        } else if (startsWithin(venue, win, dateInTz, 120)) {
          soon.push({ venue: venue, window: win, status: 'soon', minutesUntil: minutesUntilNextStart(venue, win, dateInTz) });
        }
      });
    });
    return { live: live, soon: soon };
  }
  // Live cards per hood, over the venues given (the page passes all of them, so a chip's
  // number doesn't move when another chip is toggled).
  // v2.7 C1 (TJ: "Top 20, then Show more"): one section's cut, in its current order.
  var NOW_LIST_LIMIT = 20;
  function nowListCut(list, showAll) {
    var all = list || [];
    if (showAll || all.length <= NOW_LIST_LIMIT) return { shown: all, hidden: 0, more: '' };
    var hidden = all.length - NOW_LIST_LIMIT;
    return { shown: all.slice(0, NOW_LIST_LIMIT), hidden: hidden, more: 'Show ' + hidden + ' more' };
  }
  function liveCountsByHood(venues, dateInTz) {
    var counts = {};
    nowEntries(venues, dateInTz).live.forEach(function (e) {
      counts[e.venue.hood] = (counts[e.venue.hood] || 0) + 1;
    });
    return counts;
  }
  // Inside a NOW section: happy hours first, then lunch and specials.
  function nowKindRank(win) { return win.kind === 'happy_hour' ? 0 : 1; }

  // ---- v1.20 C4: the Day Grid card describes the day it is under ----
  // "Tue: open 11am–9pm", "Sun: open 8am–3pm, 5pm–12am", "Mon: closed",
  // "Tue: closed (temporary)", "Tue: no hours on file". `closed` = the venue's own hours
  // say closed that day (the only red case here); a temporary closure is too.
  function dayHoursStatus(venue, day, tempClosed) {
    var d = DAY_SHORT[day] + ': ';
    if (tempClosed) return { text: d + 'closed (temporary)', closed: true };
    if (!hasHours(venue)) return { text: d + 'no hours on file', closed: false, none: true };
    var ranges = ((venue.hours && venue.hours[day]) || []).slice().sort(function (a, b) {
      return parseHM(a[0]) - parseHM(b[0]);
    });
    if (!ranges.length) return { text: d + 'closed', closed: true };
    return { text: d + 'open ' + ranges.map(function (r) { return fmtRangeHM(r[0], r[1]); }).join(', '), closed: false };
  }

  // ---- v1.20 C8: plain-language source notes ----
  // One sentence per window, built from the data, never the research prose:
  // "Checked on bluecoastburrito.com · 2025-01-14", plus a warning when sources disagree.
  function sourceNoteLines(venue, win) {
    var host = win.sources && win.sources.length ? hostnameOf(sourceUrl(win.sources[0])) : null;
    var out = [(host ? 'Checked on ' + host : 'Checked') + (win.last_verified ? ' · ' + win.last_verified : '')];
    if (venue.disagreements && venue.disagreements.length) out.push('Sources disagree — check before you go');
    return out;
  }

  // ---- v1.20 C10: counts follow the ticks ----
  // A zone chip's (and the map's "N live") number: every hood in the zone when it is all
  // or none, only the ticked ones when it is partly on.
  function zoneCountFor(selected, zoneHoods, stateHoods, counts) {
    var st = zoneChipState(selected, stateHoods).state;
    return (zoneHoods || []).reduce(function (n, h) {
      return n + (st === 'some' && !selected.has(h) ? 0 : (counts[h] || 0));
    }, 0);
  }

  // ---- v1.18 C1: the Neighborhoods panel ----
  // The hoods that get a chip, per zone key, in zone order: a hood with at least one
  // venue holding a happy_hour window (the v1.16 rule).
  function chipHoodsByZone(venues) {
    var hasHH = {};
    (venues || []).forEach(function (v) {
      if ((v.windows || []).some(function (w) { return w.kind === 'happy_hour'; })) hasHH[v.hood] = true;
    });
    var out = {};
    ZONES.forEach(function (z) { out[z.key] = z.hoods.filter(function (h) { return hasHH[h]; }); });
    return out;
  }
  // One group per SELECTED zone (any of its hoods selected), in zone order, each holding
  // that zone's chip hoods. Derived from the selection every time and never stored, so
  // deselecting a zone drops its group and selecting one adds it (TJ, 2026-10-25 04:04).
  function hoodPanelGroups(selected, chipHoods) {
    return ZONES.filter(function (z) {
      return (chipHoods[z.key] || []).length > 0 && z.hoods.some(function (h) { return selected.has(h); });
    }).map(function (z) {
      return { key: z.key, label: z.label, hue: z.hue, hoods: chipHoods[z.key].slice() };
    });
  }

  // ---- v1.19 C1: three zone-chip states ----
  // TJ, 2026-10-25 04:33: "not quite looking right here." A zone is 'all', 'some' or 'none'
  // of its VISIBLE hoods ticked (the chip hoods, v1.16). Hoods without a chip follow their
  // zone (index.html syncHiddenHoods), so they never decide the state. A zone with one
  // visible hood can only be all or none.
  function zoneChipState(selected, visibleHoods) {
    var of = (visibleHoods || []).length;
    var on = (visibleHoods || []).filter(function (h) { return selected.has(h); }).length;
    return { state: of > 0 && on === of ? 'all' : (on === 0 ? 'none' : 'some'), on: on, of: of };
  }
  // The tap transition (TJ 04:37): none -> all; some -> all; all -> none. The Neighborhoods
  // panel's per-group "all"/"none" control is the same transition (it only shows for all/some).
  function zoneTapTarget(state) {
    return state === 'all' ? 'none' : 'all';
  }
  // A new Set: the whole zone (hidden hoods too) turned on or off. `selected` is untouched.
  function applyZoneTap(selected, zoneKey, visibleHoods) {
    var zone = ZONES.filter(function (z) { return z.key === zoneKey; })[0];
    var next = new Set(selected);
    if (!zone) return next;
    var turnOn = zoneTapTarget(zoneChipState(selected, visibleHoods).state) === 'all';
    zone.hoods.forEach(function (h) { if (turnOn) next.add(h); else next.delete(h); });
    return next;
  }
  // v2.7 C4 (TJ: "Show just that zone"): with every zone on, a map tap selects only that
  // zone. In any other state it toggles as a chip does. zoneHoods: {zoneKey: hoods the state
  // is read from}; a zone with none is not part of "every zone".
  function mapTapSelection(selected, zoneKey, zoneHoods) {
    var keys = Object.keys(zoneHoods || {}).filter(function (k) { return zoneHoods[k].length > 0; });
    var everyOn = keys.length > 0 && keys.every(function (k) { return zoneChipState(selected, zoneHoods[k]).state === 'all'; });
    var zone = ZONES.filter(function (z) { return z.key === zoneKey; })[0];
    if (everyOn && zone) return new Set(zone.hoods);
    return applyZoneTap(selected, zoneKey, (zoneHoods || {})[zoneKey] || []);
  }
  // The Neighborhoods group heading's control: "all" while some are ticked, "none" once
  // every one is.
  // v1.20 C10: "Select all" / "Clear" (TJ's fix19 report: "none" read as a status).
  function hoodGroupControlLabel(selected, visibleHoods) {
    return zoneChipState(selected, visibleHoods).state === 'all' ? 'Clear' : 'Select all';
  }

  // ---- v1.22 C1 (TJ 13:30): the phone "Where" line and sheet ----
  // TJ: "the neighborshoods are clunky on the phone." The phone shows one line,
  // "📍 Where: <summary> ›", and a sheet that slides up. `zones` = [{label, stateHoods}] in
  // zone order, the zones the page offers (a zone with no hood to pick is left out).
  function whereSummary(selected, zones) {
    var states = (zones || []).map(function (z) {
      return { label: z.label, st: zoneChipState(selected, z.stateHoods).state };
    });
    if (states.length && states.every(function (s) { return s.st === 'all'; })) return 'All of Nashville';
    var names = states.filter(function (s) { return s.st !== 'none'; }).map(function (s) {
      return s.label + (s.st === 'some' ? ' (part)' : '');
    });
    if (!names.length) return 'Nothing selected';
    return names.slice(0, 2).join(', ') + (names.length > 2 ? ' +' + (names.length - 2) : '');
  }
  // The sheet's footer button. `n` is the number the page itself shows: the "Live now (N)"
  // heading in NOW, the "N venues with happy hours on <Day>" line in the Day Grid.
  function whereFooterLabel(tab, n, day) {
    return tab === 'grid' ? 'Show ' + n + ' on ' + DAY_LONG[day] : 'Show ' + n + ' live now';
  }
  // Android Back closes the sheet and stays on the page. Opening pushes one history entry;
  // Back (popstate) then closes the sheet. Any other close (Done, the backdrop, Escape, the
  // footer button) pops that entry itself, and the popstate that follows is swallowed.
  // `hist` is window.history (or a fake in the tests); `onClose` hides the sheet.
  function sheetHistory(hist, onClose) {
    var open = false, pushed = false, swallow = 0;
    return {
      isOpen: function () { return open; },
      open: function () {
        if (open) return false;
        open = true;
        try { hist.pushState({ hhWhere: 1 }, ''); pushed = true; } catch (e) { pushed = false; }
        return true;
      },
      close: function () {
        if (!open) return false;
        open = false;
        onClose();
        if (pushed) {
          pushed = false;
          swallow++;
          try { hist.back(); } catch (e) { swallow--; }
        }
        return true;
      },
      popstate: function () {
        if (swallow > 0) { swallow--; return 'swallowed'; }
        if (!open) return 'ignored';
        open = false;
        pushed = false;
        onClose();
        return 'closed';
      },
    };
  }

  // ---- v1.22 C2/C3 (TJ 13:09, 13:30): the chosen priority, said instead of dimmed ----
  // A window with deals but none of the chosen type: 'drinks-only' (Food first) or
  // 'food-only' (Drink first). null when it has the chosen type, or no deals at all (C5).
  function onlyBadgeFor(win, priority) {
    if (!win.deals.length) return null;
    if (priority === 'drink') return windowHasDrink(win) ? null : 'food-only';
    return windowHasFood(win) ? null : 'drinks-only';
  }
  // The Day Grid block's look. Happy hours follow the priority in both modes: a window with
  // the chosen deal type is filled ('food' amber, 'drinkfill' solid drink blue), one with only
  // the other type is the outline ('drink', 'foodline'), one with no deals is 'nodeal'.
  // Specials and lunch keep their own looks.
  function gridBlockLook(win, priority) {
    if (win.kind === 'special' || win.kind === 'lunch') return win.kind;
    if (!win.deals.length) return 'nodeal';
    if (priority === 'drink') return windowHasDrink(win) ? 'drinkfill' : 'foodline';
    return windowHasFood(win) ? 'food' : 'drink';
  }

  // ---- v1.22 C5: a window with no deals ----
  var NO_DEALS_TEXT = 'Deals not posted, ask at the bar';

  // ---- v1.22 C4 (TJ 13:09, "5–1"): the grid row's times, under the venue name ----
  // `items` = that day's [{win, startAbs}] for one venue. "4:30–6:30pm"; several windows
  // joined with " · " in start order, non-happy-hour kinds tagged ("Special 10am–2pm",
  // "Lunch 11am–2pm"); a "close" end resolved for that day ("5pm–1am"). `noDeals` is
  // NO_DEALS_TEXT when no window that day has deals, the windows' times in front of it
  // when only some lack them, else ''.
  var ROW_KIND_TAG = { special: 'Special', lunch: 'Lunch' };
  function gridRowTimes(venue, day, items) {
    var sorted = (items || []).slice().sort(function (a, b) {
      return a.startAbs - b.startAbs || (a.win.kind === 'happy_hour' ? 0 : 1) - (b.win.kind === 'happy_hour' ? 0 : 1);
    });
    // `parts` = [{tag, time}] for the page, which keeps each time range on one line.
    var seen = {}, parts = [], bare = [];
    sorted.forEach(function (it) {
      var part = { tag: ROW_KIND_TAG[it.win.kind] || '', time: windowTimeLabel(venue, it.win, day) };
      var text = (part.tag ? part.tag + ' ' : '') + part.time;
      if (!it.win.deals.length) bare.push(text);
      if (seen[text]) return;
      seen[text] = true;
      parts.push(part);
    });
    var noDeals = '';
    if (bare.length && bare.length === sorted.length) noDeals = NO_DEALS_TEXT;
    else if (bare.length) noDeals = bare.join(', ') + ': ' + NO_DEALS_TEXT.charAt(0).toLowerCase() + NO_DEALS_TEXT.slice(1);
    return {
      times: parts.map(function (p) { return (p.tag ? p.tag + ' ' : '') + p.time; }).join(' · '),
      parts: parts, noDeals: noDeals,
    };
  }

  // ---- v1.22 C6 (D3): the update check ----
  // version.txt holds APP_VERSION. Only a real version string that differs counts, so a
  // captive portal's HTML or an empty body never shows the bar.
  function versionDiffers(remote, appVersion) {
    var v = String(remote == null ? '' : remote).trim();
    return /^v\d+(\.\d+)*$/.test(v) && v !== appVersion;
  }

  // Where the hours came from, for the expanded card's one small line. hours_source
  // is free text written by the refresh; the 2026-10-23 refresh uses three shapes:
  //   "researched YYYY-MM-DD (high|med|low confidence): <url> [<url>]"
  //   "inKind map API YYYY-MM-DD (...)"
  //   "none found YYYY-MM-DD"
  // Anything else is shown as-is. unconfirmed = hours_confidence "low".
  function hoursSourceInfo(venue) {
    var src = String((venue && venue.hours_source) || '').trim();
    var dateM = src.match(/\d{4}-\d{2}-\d{2}/);
    var urlM = src.match(/https?:\/\/\S+/);
    var from;
    if (/^inKind/i.test(src)) from = 'inKind listing';
    else if (/^Google listing/i.test(src)) from = 'Google listing'; // v2.0 D3
    else if (urlM) from = hostnameOf(urlM[0]) || 'researched';
    else if (/^none found/i.test(src)) from = 'none found';
    else if (/^researched/i.test(src)) from = 'researched';
    else from = src || 'unknown';
    return {
      from: from,
      date: dateM ? dateM[0] : null,
      unconfirmed: !!venue && venue.hours_confidence === 'low',
    };
  }

  // ---- v1.7 C1: "Surprise me" = Now | Later ----
  // v1.5 built a tier ladder: live, else starting soon, else "tonight's earliest".
  // TJ, 2026-09-11: "I tested the roll again feature - doesn't change anything."
  // He was right, and the ladder was the reason. At a dead hour the third tier
  // narrowed to the ties at the SINGLE earliest start — live that is two Blue Sushi
  // rows at 11:00 — so Roll again flipped between two identical-looking cards. A
  // fallback with one candidate cannot roll.
  //
  // TJ's replacement design: "surprise me could be a now or a later option. If its
  // pushing the next live event that's not really a surprise." So there are two
  // pools and the reader picks which one to roll, and LATER is a uniform draw over
  // the whole remaining evening rather than the next thing up.
  //
  // Service day = bar time, not calendar time: it runs to 03:00 the next calendar
  // day, so 01:00 Saturday still belongs to Friday night. Every horizon below is
  // measured in minutes-from-now, which sidesteps the week-boundary wrap entirely.
  var SERVICE_DAY_END_HOUR = 3;

  function minutesUntilServiceEnd(dateInTz) {
    var t = dateInTz.hour * 60 + dateInTz.minute;
    var end = SERVICE_DAY_END_HOUR * 60;
    return t < end ? end - t : (1440 - t) + end;
  }

  // The day key the current service day is filed under (00:00-02:59 belongs to the
  // day before). Everything the card calls "today" means this, not the calendar day.
  function serviceDayOf(dateInTz) {
    var idx = DAY_INDEX[dateInTz.dayOfWeek];
    if (dateInTz.hour < SERVICE_DAY_END_HOUR) idx = (idx + 6) % 7;
    return DAYS[idx];
  }

  // Identity of one (venue, window, day) occurrence. Roll again excludes the current
  // pick by this key, so the same venue's OTHER night is still a legal draw.
  function candidateKey(c) {
    if (c && c.key) return c.key;
    var v = c.venue || {};
    return (v.id || v.name) + '|' + c.win.start + '-' + c.win.end + '|' + c.day;
  }

  function surpriseCandidate(venue, win, day, tier, startAbs) {
    return {
      key: (venue.id || venue.name) + '|' + win.start + '-' + win.end + '|' + day,
      venue: venue, win: win, day: day, tier: tier, startAbs: startAbs,
    };
  }

  // Every happy_hour occurrence on `day`, regardless of the clock. Used for the two
  // pools that are not bounded by "the rest of tonight": the rollover into tomorrow
  // and the Day Grid's selected day.
  function fullDayPool(venues, day, taken, now) {
    var out = [];
    for (var i = 0; i < venues.length; i++) {
      var venue = venues[i];
            var windows = venue.windows || [];
      for (var w = 0; w < windows.length; w++) {
        var win = windows[w];
        if (win.kind !== 'happy_hour') continue;
        if (win.days.indexOf(day) === -1) continue;
        if (now && occurrenceOff(venue, win, now, day, 1)) continue; // v1.12 C3, v2.13 paused
        var c = surpriseCandidate(venue, win, day, 'later', null);
        if (!taken || !taken[c.key]) out.push(c);
      }
    }
    return out;
  }

  // surprisePools(venues, now, {day, reachable}) -> {now, later, laterLabel, laterScope, laterDay}
  //
  //   now   = live this minute, or starting within 2h. Specials are out: "Surprise
  //           me" promises a happy hour, and an all-day special is not an event.
  //   later = everything else that still starts inside this service day. Not the
  //           earliest — the whole evening, so the roll has somewhere to go.
  //
  // Two fallbacks, in order:
  //   * `opts.day` (the Day Grid's selected day, when it is not today) replaces
  //     later with that day's full set — how a friend plans Saturday from a Tuesday
  //     couch.
  //   * an empty later (the service day is past its last start) rolls over to
  //     tomorrow's full set. Venues that are live RIGHT NOW are dropped from that
  //     rollover: being told to come back tomorrow to a bar that is open as you read
  //     it is the same non-surprise TJ complained about. This dataset makes that the
  //     common case, not a corner — nothing but Fri/Sat starts a happy hour after
  //     18:30, so any weekday afternoon lands here, and at 16:30 Tuesday 41 of the 53
  //     rollover candidates are open at that moment. If the drop empties the pool we
  //     keep the unfiltered set; a repeat beats an empty card.
  function surprisePools(venues, dateInTz, opts) {
    opts = opts || {};
    venues = venues || [];
    var t = minutesSinceWeekStart(dateInTz);
    var horizon = minutesUntilServiceEnd(dateInTz);
    var today = serviceDayOf(dateInTz);
    var gridDay = (opts.day && opts.day !== today) ? opts.day : null;

    var nowPool = [], laterPool = [], taken = {}, liveVenues = {};

    for (var i = 0; i < venues.length; i++) {
      var venue = venues[i];
      var windows = venue.windows || [];
      for (var w = 0; w < windows.length; w++) {
        var win = windows[w];
        if (win.kind !== 'happy_hour') continue;
        var intervals = resolveWindow(venue, win);

        var live = null;
        for (var a = 0; a < intervals.length; a++) {
          if (inIntervalWrapped(t, intervals[a].startAbs, intervals[a].endAbs)) { live = intervals[a]; break; }
        }
        // v1.12 C3: an occurrence on a temporarily closed date is in neither pool.
        if (live && occurrenceOff(venue, win, dateInTz, live.day, -1)) continue;
        if (live) {
          var lc = surpriseCandidate(venue, win, live.day, 'live', 0);
          nowPool.push(lc);
          taken[lc.key] = true;
          liveVenues[venue.id || venue.name] = true;
          continue; // live is Now, never Later
        }

        var soonest = null;
        for (var b = 0; b < intervals.length; b++) {
          var mins = minutesUntilWrapped(t, intervals[b].startAbs);
          if (soonest === null || mins < soonest.mins) soonest = { mins: mins, iv: intervals[b] };
        }
        if (!soonest) continue;
        if (occurrenceOff(venue, win, dateInTz, soonest.iv.day, 1)) continue;
        if (soonest.mins <= 120) {
          var sc = surpriseCandidate(venue, win, soonest.iv.day, 'soon', soonest.mins);
          nowPool.push(sc);
          taken[sc.key] = true;
          continue;
        }
        if (gridDay) continue;
        if (soonest.mins <= horizon) {
          laterPool.push(surpriseCandidate(venue, win, soonest.iv.day, 'later', soonest.mins));
        }
      }
    }

    // v1.8: a bar you cannot reach before last call is not a surprise, it is a
    // taunt. The caller supplies the predicate (it needs the reader's position and
    // travel mode, which this file deliberately knows nothing about). Only the Now
    // pool is filtered: `taken`/`liveVenues` are left alone on purpose, so a venue
    // that is open-but-unreachable tonight keeps its existing rollover treatment.
    if (typeof opts.reachable === 'function') {
      nowPool = nowPool.filter(function (c) { return opts.reachable(c) !== false; });
    }

    var laterScope = 'today', laterDay = null;
    if (gridDay) {
      laterPool = fullDayPool(venues, gridDay, taken, dateInTz);
      laterScope = 'day';
      laterDay = gridDay;
    } else if (!laterPool.length) {
      var tomorrow = DAYS[(DAY_INDEX[today] + 1) % 7];
      var all = fullDayPool(venues, tomorrow, taken, dateInTz);
      var fresh = all.filter(function (c) { return !liveVenues[c.venue.id || c.venue.name]; });
      laterPool = fresh.length ? fresh : all;
      laterScope = 'tomorrow';
      laterDay = tomorrow;
    }

    return {
      now: nowPool,
      later: laterPool,
      laterScope: laterScope,
      laterDay: laterDay,
      laterLabel: laterScope === 'today' ? 'later today'
        : laterScope === 'tomorrow' ? 'tomorrow — ' + DAY_SHORT[laterDay]
        : DAY_LONG[laterDay],
      horizonMinutes: horizon,
      serviceDay: today,
    };
  }

  // Uniform draw from ONE pool — the tier ladder is gone, the caller chose the pool.
  // `prefer` narrows to food (or drink) candidates when the pool has any, so a
  // drink-only venue never wins while a food one is available. `exclude` is the key
  // of the current pick: Roll again must move. poolSize is the honest count BEFORE
  // the exclusion, because "one of N candidates" is the line that makes the switch
  // legible; canRoll says whether Roll again has anywhere to go.
  // The pool pickSurprise actually draws from: the candidates matching Food/Drink, or
  // all of them when none match.
  function surpriseDrawPool(candidates, prefer) {
    prefer = prefer === 'drink' ? 'drink' : 'food';
    var pool = (candidates || []).slice();
    var matching = pool.filter(function (c) {
      return prefer === 'food' ? windowHasFood(c.win) : windowHasDrink(c.win);
    });
    return matching.length ? matching : pool;
  }

  function pickSurprise(candidates, rng, opts) {
    opts = opts || {};
    var pool = surpriseDrawPool(candidates, opts.prefer);
    if (!pool.length) return null;
    var draw = pool;
    if (opts.exclude) {
      var rest = pool.filter(function (c) { return candidateKey(c) !== opts.exclude; });
      if (rest.length) draw = rest;
    }
    var r = typeof rng === 'function' ? rng() : 0;
    var idx = Math.floor(r * draw.length);
    if (!(idx >= 0)) idx = 0;
    if (idx >= draw.length) idx = draw.length - 1;
    return { pick: draw[idx], poolSize: pool.length, canRoll: pool.length > 1 };
  }

  // v1.17 C2: bring an open Surprise card up to date with the pools as they are now
  // (zones, chips, Food/Drink and Drive/Walk all change them). prev is the card state
  // {mode, pick, poolSize, canRoll} or null (dismissed -> null). The chosen Now/Later
  // stays; a pick still in its pool is kept (as the fresh candidate, so live/soon and the
  // pool size are current); otherwise a new one is drawn. An empty card's mode was never
  // the reader's choice, so it re-opens by the 🎲 rule: Now when anything is on, else Later.
  function refreshSurprise(prev, pools, rng, opts) {
    if (!prev) return null;
    opts = opts || {};
    var mode = prev.pick ? prev.mode : (pools.now.length ? 'now' : 'later');
    var list = mode === 'now' ? pools.now : pools.later;
    if (prev.pick) {
      var key = candidateKey(prev.pick);
      var pool = surpriseDrawPool(list, opts.prefer);
      for (var i = 0; i < pool.length; i++) {
        if (candidateKey(pool[i]) === key) {
          return { mode: mode, pick: pool[i], poolSize: pool.length, canRoll: pool.length > 1 };
        }
      }
    }
    var res = pickSurprise(list, rng, { prefer: opts.prefer });
    return res
      ? { mode: mode, pick: res.pick, poolSize: res.poolSize, canRoll: res.canRoll }
      : { mode: mode, pick: null, poolSize: 0, canRoll: false };
  }

  // ---- Schema + semantic validation (shared by validate.js and in-page load guard) ----
  var WINDOW_KINDS = ['happy_hour', 'special', 'lunch'];
  function hasHappyHourWindow(venue) {
    return (venue.windows || []).some(function (w) { return w && w.kind === 'happy_hour'; });
  }

  // ==================== v2.0 (fix27): every happy hour, inKind or not ====================
  // A non-inKind venue: inkind false, id nv-<slug>, an official_site, no inKind fields, and
  // at least one happy_hour window. Its windows carry typed sources, and each happy_hour
  // window must clear the trust bar: the venue's own site or socials, or a guide entry the
  // guide itself confirmed in 2026. Guides are leads only; anything weaker is not added.
  var SOURCE_KINDS = ['venue', 'social', 'guide'];
  var TRUST_GUIDE_FROM = '2026-01-01';
  var NV_DUP_MILES = 0.15;
  // Deals copied from a guide (no venue or social source) must say so in the reader note,
  // naming the guide's confirmed date: "Deals as listed by <guide>, confirmed 2026-05-01."
  var GUIDE_DEALS_NOTE_RE = /\bguide\b|listed by\b/i;
  var GUIDE_DEALS_DATE_RE = /\bconfirmed 2026-\d{2}-\d{2}\b/;

  function isTypedSource(s) {
    return !!s && typeof s === 'object' && typeof s.url === 'string' && /^https?:\/\//.test(s.url) &&
      SOURCE_KINDS.indexOf(s.kind) !== -1 && typeof s.seen === 'string' && YMD_RE.test(s.seen) &&
      (s.confirmed === null || (typeof s.confirmed === 'string' && YMD_RE.test(s.confirmed)));
  }
  function trustedSources(win) {
    return ((win && win.sources) || []).filter(function (s) {
      if (!s || typeof s !== 'object') return false;
      if (s.kind === 'venue' || s.kind === 'social') return true;
      return s.kind === 'guide' && typeof s.confirmed === 'string' && s.confirmed >= TRUST_GUIDE_FROM;
    });
  }
  function passesTrustBar(win) { return trustedSources(win).length > 0; }
  function hasVenueSource(win) {
    return ((win && win.sources) || []).some(function (s) { return s && (s.kind === 'venue' || s.kind === 'social'); });
  }
  function guideDealsNoted(win) {
    var text = String((win && win.notes) || '');
    return GUIDE_DEALS_NOTE_RE.test(text) && GUIDE_DEALS_DATE_RE.test(text);
  }

  // Name and street compare, for the nv-/ik- duplicate check (and merge_v2zone.py's).
  // "Café" -> "cafe": accents are dropped, never the letter.
  function foldAccents(t) { return String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function normName(name) {
    return foldAccents(name).toLowerCase().replace(/&/g, ' and ')
      .replace(/\s+[-–—]\s+.*$/, '')            // "Puttshack - Nashville" -> "puttshack"
      .replace(/[’'`]/g, '').replace(/[^a-z0-9]+/g, ' ')
      .replace(/^the /, '').replace(/ (nashville|tn)$/, '').trim();
  }
  var STREET_ABBR = { street: 'st', avenue: 'ave', boulevard: 'blvd', road: 'rd', drive: 'dr', pike: 'pike',
    lane: 'ln', place: 'pl', court: 'ct', parkway: 'pkwy', highway: 'hwy', north: 'n', south: 's', east: 'e', west: 'w' };
  function normStreet(address) {
    var a = String(address || '').toLowerCase().split(',')[0]
      .replace(/\b(suite|ste|unit|#)\s*\S+/g, '').replace(/[.#]/g, ' ').replace(/[^a-z0-9 ]+/g, ' ');
    return a.split(/\s+/).filter(Boolean).map(function (w) { return STREET_ABBR[w] || w; }).join(' ');
  }
  // v2.0.1 (TJ: "Loosen it"): a shared street address is a duplicate only when the names
  // are similar too, since hotels and food halls hold several venues at one address
  // (Stateside Kitchen and Sushi By Bou at the Dream Hotel). Similar = after dropping
  // generic words, they share at least half the words of the shorter name.
  var NAME_GENERIC = { and: 1, the: 1, of: 1, by: 1, at: 1, bar: 1, grill: 1, kitchen: 1, restaurant: 1, cafe: 1,
    co: 1, company: 1, tavern: 1, lounge: 1, eatery: 1, social: 1, house: 1, nashville: 1, tn: 1 };
  function nameTokens(name) {
    return normName(name).split(' ').filter(function (t) { return t && !NAME_GENERIC[t]; });
  }
  function namesSimilar(a, b) {
    if (normName(a) === normName(b)) return true;
    var ta = nameTokens(a), tb = nameTokens(b);
    if (!ta.length || !tb.length) return false;
    var shared = ta.filter(function (t, i) { return ta.indexOf(t) === i && tb.indexOf(t) !== -1; }).length;
    return shared > 0 && shared * 2 >= Math.min(ta.length, tb.length);
  }
  // The nv- venue's duplicate among `others` (the same name within 0.15 mi, or the same
  // street with a similar name), or null.
  function nvDuplicateOf(v, others) {
    var n = normName(v.name), st = normStreet(v.address);
    for (var i = 0; i < others.length; i++) {
      var o = others[i];
      if (o === v) continue;
      if (st && st === normStreet(o.address) && namesSimilar(v.name, o.name)) return o;
      if (n && n === normName(o.name) && typeof v.lat === 'number' && typeof o.lat === 'number' &&
          haversineMiles(v.lat, v.lon, o.lat, o.lon) <= NV_DUP_MILES) return o;
    }
    return null;
  }
  // "nv-pinewood-social-33": lowercased name plus street number.
  function nvIdFor(name, address) {
    var num = (String(address || '').match(/^\s*(\d+)/) || [])[1];
    var slug = foldAccents(name).toLowerCase().replace(/&/g, ' and ').replace(/[’'`]/g, '')
      .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
    return 'nv-' + slug + (num ? '-' + num : '');
  }

  // ---- B1: the All / inKind only scope. Every view reads the list this returns. ----
  var SCOPE_KEY = 'hhradar-scope';
  function scopeVenues(venues, scope) {
    if (scope !== 'inkind') return venues || [];
    return (venues || []).filter(function (v) { return v.inkind === true; });
  }
  function normalizeScope(s) { return s === 'inkind' ? 'inkind' : 'all'; }

  // ---- B4: honest coverage while the zone runs roll out ----
  // coverage is {text, v2_zones_done: [zone keys]} since v2.0 (a plain string before).
  // v2.10 (fix38): the 11 research zones, the 7 core plus the four town zones. `outer` stays inKind only.
  var V2_ZONE_KEYS = ['downtown', 'gulch', 'north', 'east', 'south', 'west', 'franklin', 'rutherford', 'wilson', 'sumner', 'southeast'];
  function v2ZonesDone(coverage) {
    var done = coverage && typeof coverage === 'object' && Array.isArray(coverage.v2_zones_done) ? coverage.v2_zones_done : [];
    return V2_ZONE_KEYS.filter(function (k) { return done.indexOf(k) !== -1; });
  }
  function v2CoverageNote(coverage) {
    if (!coverage || typeof coverage !== 'object') return ''; // a v1 file: inKind only, no note
    var done = v2ZonesDone(coverage);
    if (done.length === V2_ZONE_KEYS.length) return '';
    if (!done.length) return 'Every happy hour: not yet. All areas show inKind restaurants for now.';
    var labels = done.map(function (k) {
      for (var i = 0; i < ZONES.length; i++) if (ZONES[i].key === k) return ZONES[i].label;
      return k;
    });
    return 'Every happy hour so far: ' + labels.join(', ') + '. Other areas show inKind restaurants for now.';
  }

  // v2.7 A2: every link a card can open. LinQ's source was the text "Google result: ...",
  // which the page resolved against its own path: a GitHub 404.
  var HTTP_URL_RE = /^https?:\/\/[^\s]+$/;
  function isHttpUrl(u) { return typeof u === 'string' && HTTP_URL_RE.test(u); }

  function validateVenues(data) {
    var errors = [];
    function fail(msg) { errors.push(msg); }

    if (!data || typeof data !== 'object') { fail('root: not an object'); return errors; }
    // v1.10: schema 2. Same shape as 1 plus three optional venue fields and the
    // `lunch` kind; the one semantic change is what verified_no_hh is allowed to mean.
    if (data.schema_version !== 2) fail('schema_version must be 2');
    if (typeof data.generated !== 'string') fail('generated must be a string');
    // v2.0 B4: coverage is a string (v1) or {text, v2_zones_done}.
    if (data.coverage !== undefined && typeof data.coverage !== 'string') {
      var cov = data.coverage;
      if (!cov || typeof cov !== 'object') fail('coverage must be a string or an object');
      else {
        if (typeof cov.text !== 'string') fail('coverage.text must be a string');
        if (!Array.isArray(cov.v2_zones_done)) fail('coverage.v2_zones_done must be an array');
        else cov.v2_zones_done.forEach(function (k, ki) {
          if (V2_ZONE_KEYS.indexOf(k) === -1) fail('coverage.v2_zones_done[' + ki + ']: not a research zone key: ' + k);
          if (cov.v2_zones_done.indexOf(k) !== ki) fail('coverage.v2_zones_done: duplicate ' + k);
        });
      }
    }
    if (!Array.isArray(data.venues)) { fail('venues must be an array'); return errors; }

    var seenIds = {};
    var seenTz = {};
    var knownHoods = hoodKeys();

    for (var vi = 0; vi < data.venues.length; vi++) {
      var v = data.venues[vi];
      var p = 'venues[' + vi + '] (' + (v && v.name) + ')';

      if (!v || typeof v !== 'object') { fail(p + ': not an object'); continue; }
      // v2.0: ik-<int> for inKind venues, nv-<slug> for the rest.
      if (v.inkind === true) {
        if (typeof v.id !== 'string' || !/^ik-\d+$/.test(v.id)) fail(p + ': id must match ik-<int>');
      } else if (typeof v.id !== 'string' || !/^nv-[a-z0-9]+(-[a-z0-9]+)*$/.test(v.id)) {
        fail(p + ': id must match nv-<slug>');
      }
      if (seenIds[v.id]) fail(p + ': duplicate id ' + v.id);
      seenIds[v.id] = true;
      if (typeof v.name !== 'string' || !v.name) fail(p + ': name required');
      if (typeof v.lat !== 'number') fail(p + ': lat must be a number');
      if (typeof v.lon !== 'number') fail(p + ': lon must be a number');
      if (typeof v.hood !== 'string' || knownHoods.indexOf(v.hood) === -1) fail(p + ': hood must be a known hood key');
      else if (typeof v.zone !== 'string' || v.zone !== zoneOf(v.hood)) fail(p + ': zone must equal zoneOf(hood)');
      if (v.tz !== 'America/Chicago') fail(p + ': tz must be America/Chicago');
      seenTz[v.tz] = true;
      if (v.inkind !== true && v.inkind !== false) fail(p + ': inkind must be true or false');
      if (v.status !== 'open') fail(p + ': status must be "open"');
      if (v.official_site !== undefined && v.official_site !== null && !isHttpUrl(v.official_site)) fail(p + ': official_site must be an http(s) URL');
      if (v.inkind_url !== undefined && !isHttpUrl(v.inkind_url)) fail(p + ': inkind_url must be an http(s) URL');
      if (v.inkind_app_only !== undefined && (v.inkind_app_only !== true || v.inkind !== true)) fail(p + ': inkind_app_only is true, on inKind venues only');
      if (!Array.isArray(v.windows)) { fail(p + ': windows must be an array'); continue; }
      if (typeof v.verified_no_hh !== 'boolean') fail(p + ': verified_no_hh must be boolean');
      // v2.0 A1: the non-inKind venue shape.
      if (v.inkind === false) {
        if (v.inkind_id !== undefined || v.inkind_url !== undefined) fail(p + ': a non-inKind venue has no inkind_id or inkind_url');
        if (typeof v.official_site !== 'string' || !/^https?:\/\//.test(v.official_site)) fail(p + ': official_site required (a URL)');
        if (typeof v.address !== 'string' || !v.address) fail(p + ': address required');
        if (typeof v.zip !== 'string' || !/^\d{5}$/.test(v.zip)) fail(p + ': zip must be 5 digits');
        if (!v.hours || typeof v.hours !== 'object' || Array.isArray(v.hours)) fail(p + ': hours must be an object');
        if (v.hours_confidence === undefined) fail(p + ': hours_confidence required');
        if (typeof v.hours_source !== 'string') fail(p + ': hours_source required');
        if (!hasHappyHourWindow(v)) fail(p + ': a non-inKind venue is added only with a happy_hour window');
        if (v.verified_no_hh !== false) fail(p + ': verified_no_hh must be false on a non-inKind venue');
        var dup = nvDuplicateOf(v, data.venues.filter(function (o) { return o && o.inkind === true; }));
        if (dup) fail(p + ': duplicates inKind venue ' + dup.id + ' (' + dup.name + ')');
      }
      // v1.10 (schema 2): `windows: []` no longer implies "checked, none". With
      // verified_no_hh false it means "happy hour not checked yet", and a venue whose
      // only windows are lunch/special can still be verified no-HH. The one thing that
      // stays a contradiction is claiming no happy hour next to a happy_hour window.
      if (v.verified_no_hh === true && hasHappyHourWindow(v)) {
        fail(p + ': verified_no_hh is true but the venue has a happy_hour window');
      }
      if (v.hours_confidence !== undefined &&
          v.hours_confidence !== 'high' && v.hours_confidence !== 'med' && v.hours_confidence !== 'low') {
        fail(p + ': hours_confidence must be high|med|low');
      }
      if (v.hours_notes !== undefined && typeof v.hours_notes !== 'string') fail(p + ': hours_notes must be a string');
      if (v.lunch_checked !== undefined && typeof v.lunch_checked !== 'boolean') fail(p + ': lunch_checked must be boolean');
      // v1.12: optional temporary closures, both dates inclusive, venue tz.
      if (v.temp_closed !== undefined) {
        if (!Array.isArray(v.temp_closed)) fail(p + ': temp_closed must be an array');
        else v.temp_closed.forEach(function (tc, ti) {
          var tp = p + '.temp_closed[' + ti + ']';
          if (!tc || typeof tc !== 'object') { fail(tp + ': not an object'); return; }
          var okFrom = typeof tc.from === 'string' && YMD_RE.test(tc.from);
          // v2.7 C5: `to` may be omitted (open-ended), but then the source must be dated.
          var openEnded = tc.to === undefined;
          var okTo = typeof tc.to === 'string' && YMD_RE.test(tc.to);
          if (!okFrom) fail(tp + ': from must be YYYY-MM-DD');
          if (!okTo && !openEnded) fail(tp + ': to must be YYYY-MM-DD');
          if (openEnded && !(typeof tc.seen === 'string' && YMD_RE.test(tc.seen))) fail(tp + ': an open-ended closure needs a dated source (seen: YYYY-MM-DD)');
          if (okFrom && okTo && tc.from > tc.to) fail(tp + ': from must be <= to');
          if (typeof tc.note !== 'string') fail(tp + ': note must be a string');
          if (typeof tc.source !== 'string' || !/^https?:\/\//.test(tc.source)) fail(tp + ': source must be a URL');
        });
      }

      for (var wi = 0; wi < v.windows.length; wi++) {
        var w = v.windows[wi];
        var wp = p + '.windows[' + wi + ']';
        if (!w || typeof w !== 'object') { fail(wp + ': not an object'); continue; }
        if (!Array.isArray(w.days) || w.days.length === 0) fail(wp + ': days must be non-empty array');
        else {
          var seenDay = {};
          var lastIdx = -1;
          for (var di = 0; di < w.days.length; di++) {
            var d = w.days[di];
            if (DAY_INDEX[d] === undefined) fail(wp + ': invalid day ' + d);
            else {
              if (seenDay[d]) fail(wp + ': duplicate day ' + d);
              seenDay[d] = true;
              if (DAY_INDEX[d] < lastIdx) fail(wp + ': days not in week order');
              lastIdx = DAY_INDEX[d];
            }
          }
        }
        if (typeof w.start !== 'string' || !HHMM_RE.test(w.start)) fail(wp + ': start must be HH:MM');
        if (!(w.end === 'close' || (typeof w.end === 'string' && HHMM_RE.test(w.end)))) {
          fail(wp + ': end must be HH:MM or "close"');
        }
        if (WINDOW_KINDS.indexOf(w.kind) === -1) fail(wp + ': kind invalid');
        if (!Array.isArray(w.deals)) fail(wp + ': deals must be an array');
        else {
          for (var deIdx = 0; deIdx < w.deals.length; deIdx++) {
            var deal = w.deals[deIdx];
            if (!deal || (deal.type !== 'food' && deal.type !== 'drink')) {
              fail(wp + '.deals[' + deIdx + ']: type must be food|drink');
            }
            if (!deal || typeof deal.desc !== 'string' || !deal.desc) {
              fail(wp + '.deals[' + deIdx + ']: desc required');
            }
          }
        }
        if (!Array.isArray(w.sources) || w.sources.length === 0) fail(wp + ': sources must be non-empty');
        else {
          // v2.0 A2: a source is a URL string (inKind venues only) or a typed object.
          w.sources.forEach(function (s, si) {
            if (!isHttpUrl(sourceUrl(s))) fail(wp + '.sources[' + si + ']: must be an http(s) URL');
            if (typeof s === 'string') {
              if (v.inkind === false) fail(wp + '.sources[' + si + ']: a non-inKind window needs typed sources {url, kind, seen, confirmed}');
            } else if (!isTypedSource(s)) {
              fail(wp + '.sources[' + si + ']: must be {url, kind: venue|social|guide, seen: YYYY-MM-DD, confirmed: YYYY-MM-DD|null}');
            }
          });
          // v2.0 A3: the trust bar, on every non-inKind happy hour.
          if (v.inkind === false && w.kind === 'happy_hour') {
            if (!passesTrustBar(w)) fail(wp + ': trust bar: needs a venue or social source, or a guide confirmed in 2026');
            else if (Array.isArray(w.deals) && w.deals.length && !hasVenueSource(w) && !guideDealsNoted(w)) {
              fail(wp + ': trust bar: deals without a venue or social source need notes naming the 2026-confirmed guide');
            }
          }
        }
        if (w.confidence !== 'high' && w.confidence !== 'med' && w.confidence !== 'low') {
          fail(wp + ': confidence invalid');
        }
        if (typeof w.corroborated !== 'boolean') fail(wp + ': corroborated must be boolean');
        // v1.12: when present, `notes` is reader text and this holds the research prose.
        if (w.research_notes !== undefined && typeof w.research_notes !== 'string') fail(wp + ': research_notes must be a string');
        // v2.7 C2: reader text, on the card face.
        if (w.verify_reason !== undefined && (typeof w.verify_reason !== 'string' || !w.verify_reason || /\btoday\b/i.test(w.verify_reason))) {
          fail(wp + ': verify_reason must be a non-empty string that does not say "today"');
        }
        // v2.13 (fix41 C5): dates this window is not on although the venue is open.
        if (w.paused !== undefined) {
          if (!Array.isArray(w.paused) || !w.paused.length) fail(wp + ': paused must be a non-empty array');
          else w.paused.forEach(function (pd, pi) {
            var pp = wp + '.paused[' + pi + ']';
            if (!pd || typeof pd.date !== 'string' || !YMD_RE.test(pd.date)) { fail(pp + ': date must be YYYY-MM-DD'); return; }
            if (Array.isArray(w.days) && w.days.indexOf(weekdayOfYMD(pd.date)) === -1) fail(pp + ': ' + pd.date + ' is not one of the window\'s days');
            if (!isHttpUrl(pd.source)) fail(pp + ': source must be a URL');
            if (pd.note !== undefined && typeof pd.note !== 'string') fail(pp + ': note must be a string');
          });
        }
        if (w.posted_week !== undefined) {
          var pw = w.posted_week;
          if (!pw || typeof pw.from !== 'string' || !YMD_RE.test(pw.from) || typeof pw.to !== 'string' || !YMD_RE.test(pw.to)) {
            fail(wp + ': posted_week needs from and to as YYYY-MM-DD');
          } else if (pw.from > pw.to) fail(wp + ': posted_week from must be <= to');
        }
      }
    }

    var tzSet = Object.keys(seenTz);
    if (tzSet.length > 1) fail('multiple distinct venue.tz values found: ' + tzSet.join(', '));

    return errors;
  }

  // ==================== v1.8 (fix8): drive time + navigation links ====================
  // Scope guard from BLOCK-hh-radar-fix8: no backend, no routing API, no runtime
  // libraries. The reader's position never leaves the phone — every number below is
  // computed here from a straight-line distance, and the UI says out loud that it is
  // an estimate. The maps app the reader taps into is the one that knows the traffic.

  var DRIVE_DETOUR = 1.35;   // crow-flight -> road miles, urban detour factor
  var WALK_DETOUR = 1.25;
  var WALK_MPH = 3;
  // v1.23 (fix23, TJ 14:10): "they are all over esimated by a bit - one says 12 - its 3".
  // The shown number is drive time only, as the maps app shows it: one minute to pull
  // out, then the road at the band's speed. Parking is not drive time; it is added to
  // the ARRIVAL (arrivalLeadMin) so "you'd make it" stays honest.
  var DRIVE_START_MIN = 1;   // pulling out
  var PARK_MIN = 5;          // parking and walking in, arrival math only
  // Nashville's mix: surface streets, then a parkway, then the interstate share.
  var DRIVE_BANDS = [
    { maxRoad: 3, mph: 20 },
    { maxRoad: 8, mph: 26 },
    { maxRoad: Infinity, mph: 35 },
  ];

  function rawDriveMin(road, mph) { return DRIVE_START_MIN + road / mph * 60; }

  // MONOTONIC CLAMP — flat speed bands keyed on `road` alone are not monotonic: just
  // past 3 road miles the 26 mph band charges 7.9 min where the 20 mph band charged 10
  // at its ceiling, so moving FURTHER from a bar would shorten the estimate. A reader
  // cannot be told that. Each band is therefore floored at what the slower band below
  // it charged at its own ceiling (10 min at 3 road mi, 19.5 at 8). Inside a band the
  // arithmetic is untouched; the clamp only binds just past a boundary (road 3.0-3.9 mi
  // all read 10, road 8.0-10.8 mi all read 19).
  function driveEstimateMin(miles) {
    var road = Math.max(0, Number(miles) || 0) * DRIVE_DETOUR;
    var raw = null, floor = 0;
    for (var i = 0; i < DRIVE_BANDS.length; i++) {
      var band = DRIVE_BANDS[i];
      if (road <= band.maxRoad) { raw = rawDriveMin(road, band.mph); break; }
      floor = Math.max(floor, rawDriveMin(band.maxRoad, band.mph));
    }
    if (raw === null) raw = rawDriveMin(road, DRIVE_BANDS[DRIVE_BANDS.length - 1].mph);
    return Math.round(Math.max(raw, floor));
  }

  // Three minutes to get moving, then a steady 3 mph over the same detour inflation.
  function walkEstimateMin(miles) {
    return Math.round(3 + Math.max(0, Number(miles) || 0) * WALK_DETOUR / WALK_MPH * 60);
  }

  function travelEstimateMin(miles, mode) {
    return mode === 'walk' ? walkEstimateMin(miles) : driveEstimateMin(miles);
  }

  // v1.23 C1: minutes from now until the reader is IN the venue — the shown travel
  // estimate, plus parking and walking in when driving. Walk mode has no parking add.
  // The verdict and the "you'd arrive" clock use this, never the bare estimate.
  function arrivalLeadMin(etaMin, mode) {
    if (etaMin === null || etaMin === undefined || isNaN(etaMin)) return etaMin;
    return mode === 'walk' ? etaMin : etaMin + PARK_MIN;
  }

  // "14 min" / "1 h 10". Never seconds — the input is already a rounded minute count,
  // and a drive-time estimate built from a straight line has no business being precise.
  function formatEtaMin(min) {
    if (min === null || min === undefined || isNaN(min)) return '';
    var m = Math.round(min);
    if (m < 60) return m + ' min';
    var h = Math.floor(m / 60), rest = m % 60;
    return rest === 0 ? h + ' h' : h + ' h ' + (rest < 10 ? '0' + rest : rest);
  }

  // The interval a NOW card is about: the one running this minute, else the one that
  // starts soonest. Mirrors how buildNowSections() filed the card in the first place.
  function activeOrNextInterval(venue, win, dateInTz) {
    var t = minutesSinceWeekStart(dateInTz);
    var intervals = resolveWindow(venue, win);
    for (var i = 0; i < intervals.length; i++) {
      if (inIntervalWrapped(t, intervals[i].startAbs, intervals[i].endAbs)) return intervals[i];
    }
    var best = null;
    for (var j = 0; j < intervals.length; j++) {
      var mins = minutesUntilWrapped(t, intervals[j].startAbs);
      if (best === null || mins < best.mins) best = { mins: mins, iv: intervals[j] };
    }
    return best ? best.iv : null;
  }

  var MAKE_MARGIN_MIN = 20; // "you'd make it" means 20 minutes of drinking, not 2

  // `interval` is ONE resolved interval from resolveWindow() — {startAbs, endAbs} in
  // absolute minutes since MON 00:00, so endAbs can sit past 10080 on a window that
  // crosses the week boundary. The arrival is matched to the interval the way
  // inIntervalWrapped() matches "now": try it a week either side, keep the nearest.
  function matchedArrival(nowAbs, etaMin, interval) {
    var arrival = nowAbs + etaMin;
    var mid = (interval.startAbs + interval.endAbs) / 2;
    var best = arrival;
    var candidates = [arrival - 10080, arrival + 10080];
    for (var i = 0; i < candidates.length; i++) {
      if (Math.abs(candidates[i] - mid) < Math.abs(best - mid)) best = candidates[i];
    }
    return best;
  }
  function arrivalVerdict(nowAbs, etaMin, interval) {
    if (!interval || typeof interval.endAbs !== 'number') return null;
    if (etaMin === null || etaMin === undefined || isNaN(etaMin)) return null;
    var best = matchedArrival(nowAbs, etaMin, interval);
    if (best < interval.startAbs) return 'early';
    var remaining = interval.endAbs - best;
    if (remaining >= MAKE_MARGIN_MIN) return 'make';
    if (remaining > 0) return 'close';
    return 'miss';
  }
  // v2.7.1 (TJ): minutes left on arrival, and the words the card uses. The 20-minute line is
  // unchanged; "close" now names the number instead of saying "cuts it close".
  function arrivalMinutesLeft(nowAbs, etaMin, interval) {
    return interval.endAbs - matchedArrival(nowAbs, etaMin, interval);
  }
  function verdictWords(verdict, minutesLeft) {
    if (verdict === 'make') return 'you’d make it';
    if (verdict === 'close') return 'you’d get about ' + Math.round(minutesLeft) + ' min';
    return 'you’d miss it';
  }
  // v2.7.1 (TJ): an inKind venue whose roster link has no venue page: it keeps the badge,
  // loses the button, and the card says to pay in the app. inkind_url stays in the data.
  var INKIND_APP_LINE = 'Pay with inKind in the app.';
  function inkindLink(venue) {
    return venue && venue.inkind_url && venue.inkind_app_only !== true ? venue.inkind_url : null;
  }

  // ---- navigation links ----
  // TJ, 2026-09-11: "I use waze on my phone no google maps" — and a friend handed the
  // link may use either of the others, so the app asks once and remembers.
  //
  // v1.9 (fix9): TJ, ~05:05 CDT, verbatim — "it navigates to the waze web page before
  // opening up the app so when I try to go back it closes the page completely and I have
  // to reopen from the link." An HTTPS universal/app link is a WEB PAGE first: Chrome (and
  // Safari) open a tab, load waze.com, and only then hand off, so "back" lands on a tab
  // whose history is one entry deep and closing it drops the reader out of the radar.
  // The fix is to launch the app DIRECTLY from the same page and never use a browser page
  // as the vehicle. TJ, ~05:10 CDT: "i have an android, but this should work on either."
  //
  // navUrl therefore returns BOTH urls for a choice:
  //   .app  — the direct launch (Android intent:// , iOS scheme://, Android geo:)
  //   .web  — the honest https fallback, for desktop and for "didn't open?"
  //   .builtinFallback — true when the .app url ITSELF falls back to .web without help
  //                      (Android intent:// does, via S.browser_fallback_url). When false
  //                      the caller must run the visibility timer to offer .web.
  var NAV_PLATFORMS = ['android', 'ios', 'other'];
  function detectPlatform(ua) {
    var s = String(ua || '');
    if (/android/i.test(s)) return 'android';
    if (/iphone|ipad|ipod/i.test(s)) return 'ios';
    return 'other';
  }
  // The canonical key registry — what may be stored in hhradar-navapp. 'geo' is
  // Android-only ("Default maps app"): it hands the coordinates to Android's system
  // chooser, which opens whatever the user actually has. A preference saved before
  // v1.9 ('waze'|'apple'|'google') stays valid on every platform.
  var NAV_APPS = [
    { key: 'waze', label: 'Waze' },
    { key: 'apple', label: 'Apple Maps' },
    { key: 'google', label: 'Google Maps' },
    { key: 'geo', label: 'Default maps app' },
  ];
  // What the chooser offers, per platform. Apple Maps is not a thing on Android and
  // Waze-as-an-app is not a thing on a desktop, so neither is offered where it lies.
  var NAV_APPS_BY_PLATFORM = {
    android: [
      { key: 'waze', label: 'Waze' },
      { key: 'google', label: 'Google Maps' },
      { key: 'geo', label: 'Default maps app' },
    ],
    ios: [
      { key: 'waze', label: 'Waze' },
      { key: 'apple', label: 'Apple Maps' },
      { key: 'google', label: 'Google Maps' },
    ],
    other: [
      { key: 'apple', label: 'Apple Maps' },
      { key: 'google', label: 'Google Maps' },
      { key: 'waze', label: 'Waze web' },
    ],
  };
  function navApps(platform) {
    return NAV_APPS_BY_PLATFORM[platform] || NAV_APPS_BY_PLATFORM.other;
  }
  function isNavApp(key) {
    for (var i = 0; i < NAV_APPS.length; i++) if (NAV_APPS[i].key === key) return true;
    return false;
  }
  // Six decimals is ~11cm — past any meaning for a bar's front door, but it is what
  // the data carries and truncating it would be a second, invisible rounding.
  function navWebUrl(app, ll, name) {
    if (app === 'waze') return 'https://waze.com/ul?ll=' + ll + '&navigate=yes';
    if (app === 'google' || app === 'geo') {
      return 'https://www.google.com/maps/dir/?api=1&destination=' + ll;
    }
    return 'https://maps.apple.com/?daddr=' + ll + '&q=' + encodeURIComponent(name || '');
  }
  function navUrl(app, venue, platform) {
    if (!venue || venue.lat === null || venue.lat === undefined ||
        venue.lon === null || venue.lon === undefined) {
      return { app: '', web: '', builtinFallback: false };
    }
    var ll = Number(venue.lat).toFixed(6) + ',' + Number(venue.lon).toFixed(6);
    var name = venue.name || '';
    var web = navWebUrl(app, ll, name);
    // Desktop has no app to launch: the https link IS the destination.
    if (platform !== 'android' && platform !== 'ios') {
      return { app: web, web: web, builtinFallback: true };
    }
    if (platform === 'android') {
      // Chrome's intent: syntax. An intent that resolves opens the app WITHOUT
      // unloading this page; one that doesn't resolve goes straight to
      // S.browser_fallback_url — no intermediate page either way, and no orphan tab.
      if (app === 'waze') {
        return {
          app: 'intent://?ll=' + ll + '&navigate=yes#Intent;scheme=waze;package=com.waze' +
            ';S.browser_fallback_url=' + encodeURIComponent(web) + ';end',
          web: web,
          builtinFallback: true,
        };
      }
      if (app === 'google') {
        return {
          app: 'intent://maps.google.com/maps?daddr=' + ll + '&directionsmode=driving' +
            '#Intent;scheme=https;package=com.google.android.apps.maps' +
            ';S.browser_fallback_url=' + encodeURIComponent(web) + ';end',
          web: web,
          builtinFallback: true,
        };
      }
      // 'geo:' (and any pre-v1.9 'apple' preference, which has no meaning here) goes to
      // Android's system chooser. geo: has NO fallback parameter — if nothing handles it
      // the tap does nothing — so the caller must run the visibility timer.
      return {
        app: 'geo:' + ll + '?q=' + ll + '(' + encodeURIComponent(name) + ')',
        web: web,
        builtinFallback: false,
      };
    }
    // iOS: plain schemes from the same page. Safari shows no page and no new tab; if the
    // app is absent nothing happens at all, hence builtinFallback:false everywhere here.
    if (app === 'waze') return { app: 'waze://?ll=' + ll + '&navigate=yes', web: web, builtinFallback: false };
    if (app === 'google') {
      return { app: 'comgooglemaps://?daddr=' + ll + '&directionsmode=driving', web: web, builtinFallback: false };
    }
    return {
      app: 'maps://?daddr=' + ll + '&q=' + encodeURIComponent(name),
      web: web,
      builtinFallback: false,
    };
  }
  // Only the pre-choice default: the first tap on a Directions link asks outright and
  // the answer sticks, so this is what a chooser-less fallback would open.
  function defaultNavApp(ua, platform) {
    return /iPhone|iPad|iPod|Mac/i.test(String(ua || '') + ' ' + String(platform || ''))
      ? 'apple' : 'google';
  }

  // ---- v1.9 C1: the Directions control's markup ----
  // Built here, not in index.html, so the tests can assert the thing that actually ships:
  // on a phone it is a <button> with NO href and NO target (a target is exactly how v1.8
  // spawned the orphan tab); on a desktop, where there is no app to launch, it stays a
  // plain link.
  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  var NAV_FALLBACK_MS = 1200;
  // The page is still visible this long after the tap => the app never came forward, so
  // offer the browser link rather than leaving the reader with a dead button.
  function shouldShowNavFallback(visibilityState) {
    return visibilityState === 'visible';
  }
  // The timer itself, as a pure state machine over an injected environment, so the
  // behaviour the reader actually gets is tested rather than a proxy for it (this repo
  // has no DOM in tests, by design). Returns a cancel function; the page calls it from
  // visibilitychange and pagehide, which is how "the app opened" reaches us.
  function armNavFallbackTimer(env) {
    var delay = env.delayMs == null ? NAV_FALLBACK_MS : env.delayMs;
    var id = env.setTimeout(function () {
      id = null;
      if (shouldShowNavFallback(env.visibility())) env.show();
    }, delay);
    return function cancel() {
      if (id !== null && id !== undefined) { env.clearTimeout(id); id = null; }
    };
  }
  function navControlHtml(venue, cls, app, platform) {
    if (!venue || !venue.address) return '';
    var urls = navUrl(app, venue, platform);
    if (!urls.app) return '';
    var label = venue.address + (venue.city ? ', ' + venue.city : '');
    var common = ' class="' + escapeHtml(cls) + '"' +
      ' data-nav-venue="' + escapeHtml(String(venue.id)) + '"' +
      ' aria-label="Directions to ' + escapeHtml(venue.name) + ', ' + escapeHtml(label) + '"' +
      ' onclick="event.stopPropagation()">' +
      '<span class="addr-text">' + escapeHtml(label) + '</span>' +
      '<span class="addr-go">Directions ↗</span>';
    if (platform === 'android' || platform === 'ios') {
      return '<button type="button"' + common + '</button>';
    }
    return '<a href="' + escapeHtml(urls.web) + '" target="_blank" rel="noopener"' +
      common + '</a>';
  }
  function navPickHtml(app, venue, platform) {
    var urls = navUrl(app.key, venue, platform);
    var attrs = ' class="nav-pick" data-nav-pick="' + escapeHtml(app.key) + '"';
    if (platform === 'android' || platform === 'ios') {
      return '<button type="button"' + attrs + '>' + escapeHtml(app.label) + '</button>';
    }
    return '<a' + attrs + ' href="' + escapeHtml(urls.web) + '" target="_blank" rel="noopener">' +
      escapeHtml(app.label) + '</a>';
  }

  // ---------- v1.6 C1: feedback note composition ----------
  // The optional mood chip is not a separate field on the form; it is a tag on the
  // front of the note text, so a plain-text inbox sorts itself with no schema change.
  // Pure and here (not in index.html) purely so it can be tested.
  var NOTE_MOODS = ['liked', 'idea', 'problem'];
  function composeNote(mood, text) {
    var body = String(text == null ? '' : text).trim();
    if (!body) return '';
    if (NOTE_MOODS.indexOf(mood) < 0) return body;
    return '[' + mood + '] ' + body;
  }

  return {
    DAYS: DAYS,
    DAY_INDEX: DAY_INDEX,
    parseHM: parseHM,
    resolveWindow: resolveWindow,
    isActive: isActive,
    startsWithin: startsWithin,
    nextStart: nextStart,
    emptyStateNext: emptyStateNext,
    nextStartAcrossVenues: nextStartAcrossVenues,
    isStale: isStale,
    isUnverified: isUnverified,
    windowHasFood: windowHasFood,
    windowWarnings: windowWarnings,
    validateVenues: validateVenues,
    minutesSinceWeekStart: minutesSinceWeekStart,
    minutesUntilEnd: minutesUntilEnd,
    minutesUntilNextStart: minutesUntilNextStart,
    isAllDay: isAllDay,
    bestSourceUrl: bestSourceUrl,
    haversineMiles: haversineMiles,
    sourceUrl: sourceUrl,
    SOURCE_KINDS: SOURCE_KINDS,
    TRUST_GUIDE_FROM: TRUST_GUIDE_FROM,
    NV_DUP_MILES: NV_DUP_MILES,
    isTypedSource: isTypedSource,
    passesTrustBar: passesTrustBar,
    guideDealsNoted: guideDealsNoted,
    normName: normName,
    normStreet: normStreet,
    nvDuplicateOf: nvDuplicateOf,
    namesSimilar: namesSimilar,
    nvIdFor: nvIdFor,
    SCOPE_KEY: SCOPE_KEY,
    scopeVenues: scopeVenues,
    normalizeScope: normalizeScope,
    V2_ZONE_KEYS: V2_ZONE_KEYS,
    v2ZonesDone: v2ZonesDone,
    v2CoverageNote: v2CoverageNote,
    nearestNeighborhood: nearestNeighborhood,
    NEIGHBORHOOD_CENTROIDS: NEIGHBORHOOD_CENTROIDS,
    lintDealDesc: lintDealDesc,
    lintVenues: lintVenues,
    ZONES: ZONES,
    CORE_ZONE_KEYS: CORE_ZONE_KEYS,
    hoodKeys: hoodKeys,
    zoneOf: zoneOf,
    isCoreHood: isCoreHood,
    CORE_MAP_BBOX: CORE_MAP_BBOX,
    coreHoodCentroids: coreHoodCentroids,
    applyHoodFilter: applyHoodFilter,
    serializeHoodSelection: serializeHoodSelection,
    deserializeHoodSelection: deserializeHoodSelection,
    projectLatLon: projectLatLon,
    polygonArea: polygonArea,
    pointInPolygon: pointInPolygon,
    voronoiCells: voronoiCells,
    MAP_EXTENT: MAP_EXTENT,
    MAP_EXEMPT_HOODS: MAP_EXEMPT_HOODS,
    MAP_VIEW_W: MAP_VIEW_W,
    MAP_VIEW_H: MAP_VIEW_H,
    projectToView: projectToView,
    zoneContains: zoneContains,
    ZONE_POLYGONS: ZONE_POLYGONS,
    ZONE_LABEL_ANCHORS: ZONE_LABEL_ANCHORS,
    ZONE_MAP_LABELS: ZONE_MAP_LABELS,
    RIVER: RIVER,
    INTERSTATES: INTERSTATES,
    zoneLabelBox: zoneLabelBox,
    zoneLabelBoxes: zoneLabelBoxes,
    rectsIntersect: rectsIntersect,
    labelBlockClearance: labelBlockClearance,
    windowHasDrink: windowHasDrink,
    hasIntervalOn: hasIntervalOn,
    dayCoverageCounts: dayCoverageCounts,
    pickSurprise: pickSurprise,
    refreshSurprise: refreshSurprise,
    surprisePools: surprisePools,
    candidateKey: candidateKey,
    serviceDayOf: serviceDayOf,
    minutesUntilServiceEnd: minutesUntilServiceEnd,
    DAY_SHORT: DAY_SHORT,
    DAY_LONG: DAY_LONG,
    composeNote: composeNote,
    hoursStatus: hoursStatus,
    weekHours: weekHours,
    openBands: openBands,
    tempClosureOn: tempClosureOn,
    tempClosedFor: tempClosedFor,
    windowTempClosedNow: windowTempClosedNow,
    pausedOn: pausedOn,
    dayOff: dayOff,
    fmtDateRanges: fmtDateRanges,
    offDatesLine: offDatesLine,
    holidayNote: holidayNote,
    dateOfDay: dateOfDay,
    addDaysYMD: addDaysYMD,
    weekdayOfYMD: weekdayOfYMD,
    outsideHoursDays: outsideHoursDays,
    lintOutsideHours: lintOutsideHours,
    gridAxisStart: gridAxisStart,
    gridBlockStarts: gridBlockStarts,
    tipSectionHtml: tipSectionHtml,
    REFBAR_KEY: REFBAR_KEY,
    refBarDismissed: refBarDismissed,
    dismissRefBar: dismissRefBar,
    GRID_DEFAULT_START: GRID_DEFAULT_START,
    GRID_EARLIEST_START: GRID_EARLIEST_START,
    dealPriceLabel: dealPriceLabel,
    formatDays: formatDays,
    fmtHM: fmtHM,
    fmtRangeHM: fmtRangeHM,
    windowWhenLabel: windowWhenLabel,
    venueScheduleParts: venueScheduleParts,
    countVerb: countVerb,
    chipHoodsByZone: chipHoodsByZone,
    hoodPanelGroups: hoodPanelGroups,
    zoneChipState: zoneChipState,
    zoneTapTarget: zoneTapTarget,
    applyZoneTap: applyZoneTap,
    hoodGroupControlLabel: hoodGroupControlLabel,
    whereSummary: whereSummary,
    whereFooterLabel: whereFooterLabel,
    sheetHistory: sheetHistory,
    onlyBadgeFor: onlyBadgeFor,
    gridBlockLook: gridBlockLook,
    NO_DEALS_TEXT: NO_DEALS_TEXT,
    gridRowTimes: gridRowTimes,
    versionDiffers: versionDiffers,
    closeHMOn: closeHMOn,
    windowTimeLabel: windowTimeLabel,
    compactRangeHM: compactRangeHM,
    KIND_LABEL: KIND_LABEL,
    windowLine: windowLine,
    dayHoursStatus: dayHoursStatus,
    sourceNoteLines: sourceNoteLines,
    zoneCountFor: zoneCountFor,
    hoursSourceInfo: hoursSourceInfo,
    hasHours: hasHours,
    WINDOW_KINDS: WINDOW_KINDS,
    driveEstimateMin: driveEstimateMin,
    walkEstimateMin: walkEstimateMin,
    travelEstimateMin: travelEstimateMin,
    nowEntries: nowEntries,
    liveCountsByHood: liveCountsByHood,
    nowKindRank: nowKindRank,
    hoursCaveat: hoursCaveat,
    hasHoursCaveat: hasHoursCaveat,
    arrivalLeadMin: arrivalLeadMin,
    PARK_MIN: PARK_MIN,
    formatEtaMin: formatEtaMin,
    activeOrNextInterval: activeOrNextInterval,
    arrivalVerdict: arrivalVerdict,
    MAKE_MARGIN_MIN: MAKE_MARGIN_MIN,
    NAV_APPS: NAV_APPS,
    NAV_PLATFORMS: NAV_PLATFORMS,
    NAV_FALLBACK_MS: NAV_FALLBACK_MS,
    navApps: navApps,
    detectPlatform: detectPlatform,
    shouldShowNavFallback: shouldShowNavFallback,
    armNavFallbackTimer: armNavFallbackTimer,
    navControlHtml: navControlHtml,
    navPickHtml: navPickHtml,
    escapeHtml: escapeHtml,
    isNavApp: isNavApp,
    navUrl: navUrl,
    defaultNavApp: defaultNavApp,
    verifyInfo: verifyInfo,
    arrivalMinutesLeft: arrivalMinutesLeft,
    verdictWords: verdictWords,
    INKIND_APP_LINE: INKIND_APP_LINE,
    inkindLink: inkindLink,
    postedRangeLabel: postedRangeLabel,
    nowListCut: nowListCut,
    NOW_LIST_LIMIT: NOW_LIST_LIMIT,
    gridEdgeLabel: gridEdgeLabel,
    mapTapSelection: mapTapSelection,
    isHttpUrl: isHttpUrl,
  };
});
