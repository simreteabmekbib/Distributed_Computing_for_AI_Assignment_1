#include <stdio.h>
#include <math.h>

// T_serial = n^2
double T_serial(double n) {
    return n * n;
}

// T_parallel = n^2 / p + log2(p)
double T_parallel(double n, double p) {
    return (n * n) / p + log2(p);
}

// Speedup = T_serial / T_parallel
double speedup(double n, double p) {
    return T_serial(n) / T_parallel(n, p);
}

// Efficiency = Speedup / p
double efficiency(double n, double p) {
    return speedup(n, p) / p;
}

int main() {
    printf("%5s %8s %10s %12s\n", "n", "p", "Speedup", "Efficiency");
    printf("------------------------------------------------\n");

    double n_values[] = {10, 20, 40, 80, 160, 320};
    double p_values[] = {1, 2, 4, 8, 16, 32, 64, 128};
    int n_count = 6, p_count = 8;

    for (int i = 0; i < n_count; i++) {
        double n = n_values[i];
        for (int j = 0; j < p_count; j++) {
            double p = p_values[j];
            double s = speedup(n, p);
            double e = efficiency(n, p);
            printf("%5.0f %8.0f %10.3f %12.3f\n", n, p, s, e);
        }
        printf("\n");
    }

    return 0;
}
