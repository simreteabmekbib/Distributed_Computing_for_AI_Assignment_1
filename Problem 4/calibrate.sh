#!/bin/bash
# Usage: ./calibrate.sh <program> [threads]
# e.g. ./calibrate.sh ./pi_serial
prog=$1
threads=$2

N=1000000
while true; do
  if [[ -n "$threads" ]]; then
    out=$($prog $N $threads 2>/dev/null)
  else
    out=$($prog $N 2>/dev/null)
  fi
  # extract time line
  t=$(echo "$out" | awk '/time =/ {print $3}')
  if [[ -z "$t" ]]; then
    echo "Failed to run $prog $N"
    exit 1
  fi
  echo "N=$N time=$t"
  # if >= 5 sec break
  awk -v T="$t" 'BEGIN{if(T>=5) exit 0; else exit 1}'
  if [[ $? -eq 0 ]]; then
    echo "Chosen N = $N"
    break
  fi
  N=$((N*2))
  # avoid overflow
  if [[ $N -gt 1000000000000 ]]; then
    echo "N too big, stop"
    break
  fi
done
