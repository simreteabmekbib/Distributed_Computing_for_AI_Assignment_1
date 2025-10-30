// pi_openmp.c
#include <stdio.h>
#include <stdlib.h>
#include <sys/time.h>
#include <omp.h>

double get_time_sec() {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return tv.tv_sec + tv.tv_usec * 1e-6;
}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <num_iterations>\n", argv[0]);
        return 1;
    }
    long long N = atoll(argv[1]);
    double start = get_time_sec();

    double sum = 0.0;
    #pragma omp parallel for reduction(+:sum)
    for (long long i = 0; i < N; ++i) {
        double x = (i + 0.5) / (double)N;
        sum += 4.0 / (1.0 + x*x);
    }
    double pi = sum / (double)N;
    double end = get_time_sec();

    printf("pi = %.15f\n", pi);
    printf("time = %.6f\n", end - start);

    return 0;
}

