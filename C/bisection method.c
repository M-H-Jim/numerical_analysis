#include <stdio.h>
#include <math.h>

// Bisection Method / Binary Search Method / Interval Halving Method
// Complexity O(log((b - a) / tolerance)), O(iteration)


void putchar_n(char c, unsigned short n) {
    while (n--) putchar(c);
    putchar('\n');
}


double function(double x) {
    return 5 * x * log10(x) - 6;   // this returns f(x);
}

void bisectionMethod(double a, double b, double tolerance, unsigned short iteration) {
    printf("The Bisection Method\n");
    putchar_n('-', 100);
    
    printf("%5s %10s %15s %15s %15s %15s\n", "n", "a", "b", "m", "f(m)", "Error");
    putchar_n('-', 100);
    
    
    unsigned short i = 0;
    double m, fm, errorBound;
    //~ double maxIteration = ceil(log2((b - a) / tolerance));
    double fa = function(a);
    
    while (i < iteration) {
        m = a + (b - a) / 2;
        fm = function(m);
        errorBound = (b - a) / 2;
        
        printf("%5d %15.12f %15.12f %15.12f %15.12e %15.12f\n", i + 1, a, b, m, fm, errorBound);
        putchar_n('-', 100);
        
        if (fm == 0.0 || errorBound < tolerance) {
            printf("\nOUTPUT: x = %.15f\n", m); return;
        }
        if (fa * fm > 0) a = m, fa = fm;
        else b = m;
        i++;
    }
    printf("Method fails after %d iterations\n", iteration);
}

int main(void) {
    bisectionMethod(2, 3, 0.000000000005, 50);
    return 0;
}
