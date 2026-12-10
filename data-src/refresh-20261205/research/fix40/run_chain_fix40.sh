#!/bin/sh
# fix40: the whole data chain, reproducible from the batch outputs and the executor's files (run from this folder).
set -e
H=$(cd "$(dirname "$0")" && pwd); R=$H/..; T=$R/../../refresh-20261102; O=$R/..
python3 "$H/combine_fix40.py"
for z in wilson sumner southeast; do
  python3 "$T/geocode_v2zone.py" "$R/research-$z.json" "$R/geocoded-$z.json"
  python3 "$H/finish_fix40.py" $z
  python3 "$T/apply_google_hours.py" "$R/geocoded-$z.json" "$H/hours-google.json" --date 2026-12-10
done
python3 "$T/merge_v2zone.py" "$O/venues-20261210-08-rutherford.json" wilson "$R/geocoded-wilson.json" --date 2026-12-10 --out "$O/venues-20261210-09-wilson.json"
python3 "$T/merge_v2zone.py" "$O/venues-20261210-09-wilson.json" sumner "$R/geocoded-sumner.json" --date 2026-12-10 --out "$O/venues-20261210-10-sumner.json"
python3 "$T/merge_v2zone.py" "$O/venues-20261210-10-sumner.json" southeast "$R/geocoded-southeast.json" --date 2026-12-10 --out "$O/venues-20261210-11-southeast.json"
