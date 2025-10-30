#!/bin/bash
# Usage: ./run_experiments.sh <N> <output_csv>
N=$1
OUT=$2
if [[ -z "$N" || -z "$OUT" ]]; then
  echo "Usage: $0 <N> <output.csv>"
  exit 1
fi

echo "impl,threads,time" > $OUT

# Serial baseline
t=$(./pi_serial $N | awk '/time =/ {print $3}')
echo "serial,1,$t" >> $OUT

# Pthreads: 1,2,4,8,16
for T in 1 2 4 8 16; do
  t=$(./pi_pthreads $N $T | awk '/time =/ {print $3}')
  echo "pthreads,$T,$t" >> $OUT
done

# OpenMP: set OMP_NUM_THREADS and run
for T in 1 2 4 8 16; do
  export OMP_NUM_THREADS=$T
  t=$(./pi_openmp $N | awk '/time =/ {print $3}')
  echo "openmp,$T,$t" >> $OUT
done

echo "Done. Results in $OUT"
