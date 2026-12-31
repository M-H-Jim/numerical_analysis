def f(x):
    return x**2
def simpsonOneThird(a, b, n):
    if n % 2 != 0:
        raise ValueError("n must be even for Simpson's 1/3 rule")
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        if i % 2 == 0:
            s += 2 * f(a + i * h)
        else:
            s += 4 * f(a + i * h)
    result = (h / 3) * s
    return result

a = float(input("Enter the lower limit a: "))
b = float(input("Enter the upper limit b: "))
n = int(input("Enter the number of subintervals n(even) :"))

result = simpsonOneThird(a, b, n)
print(f"\nApproximate value of the integral = {result: .6f}")