def f(x):
    return x**2
def trapezoidalRule(a, b, n):
    h = (b - a) / n
    s = (f(a) + f(b)) / 2
    for i in range(1, n):
        s += f(a + i * h)
    return h * s

a = float(input("Enter the lower limit a: "))
b = float(input("Enter the upper limit b: "))
n = int(input("Enter the number of subintervals n :"))

results = trapezoidalRule(a, b, n)
print(f"\nApproximate value of the integral = {results:.6f}")