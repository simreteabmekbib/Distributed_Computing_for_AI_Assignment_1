// pi_pthreads.c
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <sys/time.h>

typedef struct {
    long long start;
    long long end; // exclusive
    double partial;
    long long N;
} thread_arg_t;

double get_time_sec() {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return tv.tv_sec + tv.tv_usec * 1e-6;
}

void *thread_func(void *arg) {
    thread_arg_t *ta = (thread_arg_t*)arg;
    double sum = 0.0;
    for (long long i = ta->start; i < ta->end; ++i) {
        double x = (i + 0.5) / (double)ta->N;
        sum += 4.0 / (1.0 + x*x);
    }
    ta->partial = sum;
    return NULL;
}

int main(int argc, char *argv[]) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <num_iterations> <num_threads>\n", argv[0]);
        return 1;
    }
    long long N = atoll(argv[1]);
    int T = atoi(argv[2]);
    if (T <= 0) T = 1;

    pthread_t *threads = malloc(sizeof(pthread_t) * T);
    thread_arg_t *args = malloc(sizeof(thread_arg_t) * T);

    long long base = N / T;
    long long rem = N % T;
    long long idx = 0;

    for (int t = 0; t < T; ++t) {
        long long chunk = base + (t < rem ? 1 : 0);
        args[t].start = idx;
        args[t].end = idx + chunk;
        args[t].partial = 0.0;
        args[t].N = N;
        idx += chunk;
    }

    double start = get_time_sec();
    for (int t = 0; t < T; ++t) {
        if (pthread_create(&threads[t], NULL, thread_func, &args[t]) != 0) {
            perror("pthread_create");
            return 1;
        }
    }
    for (int t = 0; t < T; ++t) {
        pthread_join(threads[t], NULL);
    }
    double sum = 0.0;
    for (int t = 0; t < T; ++t) sum += args[t].partial;
    double pi = sum / (double)N;
    double end = get_time_sec();

    printf("pi = %.15f\n", pi);
    printf("time = %.6f\n", end - start);

    free(threads);
    free(args);
    return 0;
}

