import math

def putchar_n(c, n):
    print(c * n)
def function(x):
    return x**3 - 2 * x - 5
def derivative(x):
    return 3 * x**2 - 2

def newtonRaphsonMethod(p0, tolerance, iteration):
    print("The Newton-Raphson Method")
    putchar_n('-', 100)
    
    print(f"{'n':>5} {'p0':>10} {'p':>15} {'f(p0)':>15} {'f(p)':>15} {'Error':>15}")
    putchar_n('-', 100)
    
    i = 1; p = 0; errorBound = 0;
    
    while i <= iteration:
        fp0  = function(p0)
        dfp0 = derivative(p0)
        
        if dfp0 == 0:
            print("Method fails: derivative is zero.")
            return
        p = p0 - fp0 / dfp0
        errorBound = abs(p - p0)
        
        print(f"{i:5d} {p0:15.12f} {p:15.12f} {fp0:15.12f} {function(p):15.12f} {errorBound:15.12f}")
        putchar_n('-', 100)
        
        if errorBound < tolerance:
            print(f"\nOUTPUT: x = {p:.15f}")
            return
        
        i += 1
        p0 = p
    print(f"Method fails after {iteration} iterations")
    
newtonRaphsonMethod(3, 0.0000000000001, 40)
        
        
        
        