#!/bin/bash
# fix41: rebuild the whole chain from venues-20261210-12 (idempotent). Run from this folder.
set -e
D=2026-12-22; T=../refresh-20261102; P=../refresh-20261205
python3 $T/apply_corrections.py $P/venues-20261210-12-rutherford-b.json research/corr-01-roster.json venues-20261222-01-roster-corr.json --date $D | tail -1
python3 make_overrides.py venues-20261222-01-roster-corr.json
python3 $P/build_recheck_corr.py venues-20261222-01-roster-corr.json research/recheck/results research/recheck/overrides.json research/recheck/corrections-02-recheck.json research/recheck/tally-02-recheck.json --date $D | head -2
python3 $T/apply_corrections.py venues-20261222-01-roster-corr.json research/recheck/corrections-02-recheck.json venues-20261222-02-recheck-corr.json --date $D > research/recheck/apply-02.log
python3 $P/add_inkind_20261208.py venues-20261222-02-recheck-corr.json research/roster-diff-20261222.json research/inkind-new/new-inkind-merged.json research/inkind-new/hoods.json venues-20261222-03-inkind-new.json --date $D --skip ik-14555 --merge ik-23987=nv-cherries-839 > research/inkind-new/add.log
cat research/inkind-new/add.log
python3 $T/merge_v2zone.py venues-20261222-03-inkind-new.json southeast research/geocoded-southeast-b.json --addendum --suffix b --date $D --out venues-20261222-04-southeast-b.json > research/pooky/merge.log
tail -4 research/pooky/merge.log
python3 make_holiday_corr.py venues-20261222-04-southeast-b.json research/holiday/manual.json research/corr-05-holiday.json research/holiday/table.json > research/holiday/build.log
tail -1 research/holiday/build.log; grep "NO ID\|not on the radar" research/holiday/build.log || true
python3 $T/apply_corrections.py venues-20261222-04-southeast-b.json research/corr-05-holiday.json venues-20261222-05-holiday.json --date $D > research/holiday/apply.log
tail -2 research/holiday/apply.log
python3 fix41_coverage.py venues-20261222-05-holiday.json
