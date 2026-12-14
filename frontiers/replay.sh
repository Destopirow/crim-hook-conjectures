#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp="$(mktemp -d)"
# Only the scratch build products made by this script are removed.
trap 'rm -f "$tmp/checkq"; rmdir "$tmp"' EXIT
${CXX:-g++} -O3 -std=c++17 verify_quotients.cc -o "$tmp/checkq"
{
 "$tmp/checkq" rows 9 5 0
 "$tmp/checkq" rows 6 4 0
 "$tmp/checkq" rows 4 5 1
 "$tmp/checkq" runs 4 4 0
 "$tmp/checkq" runs 3 5 1
} | diff -u quotient-replay.log -
python3 -B verify_diagonal_independent.py | diff -u diagonal-replay.log -
python3 -B verify_area_independent.py | diff -u area-replay.log -
echo "PASS: independent quotient, diagonal, and fixed-area checks."
