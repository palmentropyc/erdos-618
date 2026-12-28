#!/bin/sh
# Runs every check, also with python -O, and three controls that must be rejected.
# Exits non-zero if a check fails, or if a control is accepted or fails with another message than expected.
# Needs Python 3.9 or later, no packages.
set -eu
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
mkdir -p logs
run() {  # log name, then the command
  log="logs/$1.log"; shift
  if "$PY" -B "$@" > "$log" 2>&1; then echo "ok        $*"; else echo "FAIL      $*"; cat "$log"; exit 1; fi
}
control() {  # log name, the expected message, then the command
  log="logs/$1.log"; msg="$2"; shift 2
  if "$PY" -B "$@" > "$log" 2>&1; then echo "CONTROL ACCEPTED: $*"; exit 1; fi
  if ! grep -qxF "FAILED: $msg" "$log"; then echo "CONTROL DIED FOR ANOTHER REASON: $*"; cat "$log"; exit 1; fi
  echo "rejected  $*"
}
for f in check_template check_construction check_inequalities; do
  run "$f" "code/$f.py"
  run "$f-O" -O "code/$f.py"
  grep -q "^OK $f" "logs/$f.log"
done
control control-copies 'q = 3: triangle in the template' code/check_template.py control-copies
control control-conflict 'matching: triangle in G + I' code/check_construction.py control-conflict
control control-ratio 'Case 1: sum of (e/A)^t' code/check_inequalities.py control-ratio
echo "ALL PASSED"
