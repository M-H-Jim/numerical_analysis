import math

def function(x):
    return math.exp(x)

def derivative(x, n):
    return math.exp(x)

def taylorTheorem(a, x, degree):
    print("Taylor's Theorem")
    print(f"{'n':>5} {'Derivative':>20} {'Term':>20} {'Approximation':>20}")

    p = 0

    for i in range(degree + 1):
        fi = derivative(a, i)
        term = (fi * (x - a) ** i) / math.factorial(i)
        p += term
        print(f"{i:5d} {fi:20.12f} {term:20.12f} {p:20.12f}")
    
    actual = function(x)
    errorBound = abs(actual - p)
    
    print(f"\nOUTPUT: Approximation = {p:.15f}")
    print(f"Actual Value: {actual:.15f}")
    print(f"Absolute Error: {errorBound:.15f}")

taylorTheorem(0, 1, 5)
