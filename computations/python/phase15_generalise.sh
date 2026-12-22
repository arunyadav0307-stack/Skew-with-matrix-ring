#!/bin/sh
# Phase 15 Task 4: exact full-lattice dual-containing counts for feasible neighbouring cases (both twists).
# Requires: gcc, python3 (numpy not needed). Writes results/outer_twist/phase15_gen_*.txt via the C enumerator.
set -e
cd "$(dirname "$0")"
OUT=../../results/outer_twist/phase15_enum_summaries
mkdir -p "$OUT"
gcc -O2 -Wall -o /tmp/phase15_enum phase15_enum.c
for case in "3 2 1" "5 2 1" "3 3 1" "5 3 1" "3 4 1" "3 5 1" "5 4 1" "3 6 1" "3 2 2" "5 2 2" "3 2 3" "3 3 2"; do
  set -- $case
  p=$1; k=$2; m=$3
  for c in 1 $((p-1)); do
    python3 phase15_ring_export.py $p $k $m $c > /dev/null
    if [ $c -eq 1 ]; then tag=p1; else tag=m1; fi
    /tmp/phase15_enum ../../results/outer_twist/phase15_input_p${p}_k${k}_m${m}_c${tag}.txt $((2*k*m)) $OUT/gen_p${p}_k${k}_m${m}_${tag} > /dev/null
    echo "== p=$p k=$k m=$m twist=$tag"; cat $OUT/gen_p${p}_k${k}_m${m}_${tag}_summary.txt
  done
done
