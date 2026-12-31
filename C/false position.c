#include <stdio.h>
#include <math.h>

// False Position Method, Regula Falsi Method, Method of Chords
// Complexity O(iteration)



void putchar_n(char c, unsigned short n) {
    while (n--) putchar(c);
    putchar('\n');
}


double function(double x) {
    return pow(x, 3) - 2 * x - 5;   // this returns f(x);
}

void falsePositionMethod(double a, double b, double tolerance, unsigned short iteration) {
    printf("The False Position Method\n");
    putchar_n('-', 100);
    
    printf("%5s %10s %15s %15s %15s %15s\n", "n", "a", "b", "m", "f(m)", "Error");
    putchar_n('-', 100);
    
    unsigned short i = 0;
    double fa = function(a);
    double fb = function(b);
    
    while (i < iteration) {
        
        double p = b - fb * (b - a) / (fb - fa);
        double fp = function(p);
        double errorBound = fabs(p - b);
        
        printf("%5d %15.12f %15.12f %15.12f %15.12f %15.12f\n", i + 1, a, b, p, fp, errorBound);
        putchar_n('-', 100);
        if (errorBound < tolerance) {
            printf("\nOUTPUT: x = %.15f\n", p); return;
        }
        if (fp * fb < 0) a = b, fa = fb;
        b = p, fb = fp;
        i++;
    }
    printf("\nMethod fails after %d iterations.\n", iteration);
}

int main(void) {
    falsePositionMethod(2, 3, 0.00000000000001, 44);
}
