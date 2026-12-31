import math

def putchar_n(c, n):
    print(c * n)

def function(x):
    return 1 / ((x + 1)**(1/2))


def fixedPointIterationMethod(p0, tolerance, iteration):
    print("The Fixed-Point Iteration Method")
    putchar_n('-', 100)
    
    print(f"{'n':>5} {'p0':>15} {'p':>15} {'Error':>15}")
    putchar_n('-', 100)
    
    i = 1; p = 0; errorBound = 0;
    
    while i <= iteration:
        p = function(p0)
        errorBound = abs(p - p0)
        
        print(f"{i:5d} {p0:15.12f} {p:15.12f} {errorBound:15.12f}")
        putchar_n('-', 100)
        
        if errorBound < tolerance:
            print(f"\nOUTPUT: x = {p:.15f}")
            return
        
        i += 1
        p0 = p
    print(f"Method fails after {iteration} iterations")


fixedPointIterationMethod(0.75, 0.0001, 40)
