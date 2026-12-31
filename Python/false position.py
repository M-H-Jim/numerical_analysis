import math

def putchar_n(c, n):
    print(c * n)

def function(x):
    return x * x * x - x - 4


def falsePositionMethod(a, b, tolerance, iteration):
    print("The False Position Method")
    putchar_n('-', 100)
    
    print(f"{'n':>5} {'a':>10} {'b':>15} {'m':>15} {'f(m)':>15} {'Error':>15}")
    putchar_n('-', 100)
    
    i = 0
    fa = function(a)
    fb = function(b)
    
    while i < iteration:
        p = b - fb * (b - a) / (fb - fa)
        fp = function(p)
        errorBound = abs(p - b)
        
        print(f"{i + 1:5d} {a:15.12f} {b:15.12f} {p:15.12f} {fp:15.12f} {errorBound:15.12f}")
        putchar_n('-', 100)
        
        if errorBound < tolerance:
            print(f"\nOUTPUT: x = {p:.15f}"); return
        if fp * fb < 0:
            a, fa = b, fb
        b, fb = p, fp
        i += 1
    print(f"Method fails after {iteration} iterations")

falsePositionMethod(1, 2, 0.000000000000000005, 40)












