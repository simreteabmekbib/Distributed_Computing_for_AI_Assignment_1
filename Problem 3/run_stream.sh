#!/bin/bash
THREADS="1 2 4 8 16"
for t in $THREADS; do
    echo "=== STREAM: $t OpenMP Threads ===" | tee -a stream_results.txt
    export OMP_NUM_THREADS=$t
    ./stream_omp | tee -a stream_results.txt
    echo "" >> stream_results.txt
done
