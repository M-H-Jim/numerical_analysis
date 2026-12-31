import math

def putchar_n(c, n):
    print(c * n)

def function(x):
    return 4 * math.exp(-x) * math.sin(x) - 1


def bisectionMethod(a, b, tolerance, iteration):
    print("The Bisection Method")
    putchar_n('-', 100)
    
    print(f"{'n':>5} {'a':>10} {'b':>15} {'m':>15} {'f(m)':>15} {'Error':>15}")
    putchar_n('-', 100)
    
    i = 0; m = 0; fm = 0; errorBound = 0;
    # ~ maxIteration = math.ceil(math.log2(math.abs(b - a) / tolerance))
    fa = function(a)
    
    while i < iteration:
        m = a + (b - a) / 2
        fm = function(m)
        errorBound = (b - a) / 2
        
        print(f"{i + 1:5d} {a:15.12f} {b:15.12f} {m:15.12f} {fm:15.12f} {errorBound:15.12f}")
        putchar_n('-', 100)
        
        if fm == 0 or errorBound < tolerance:
            print(f"\nOUTPUT: x = {m:.15f}"); return
        if fa * fm > 0:
            a = m
            fa = fm
        else:
            b = m
        i += 1
    print(f"Method fails after {iteration} iterations")

bisectionMethod(0, 0.5, 0.0001, 16)











