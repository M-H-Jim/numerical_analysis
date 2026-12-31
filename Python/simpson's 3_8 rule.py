def f(x):
    return x**2
def simpsonThreeEight(a, b, n):
    if n % 3 != 0:
        raise ValueError("n must be a multiple of 3 for Simpson's 3/8 rule")
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        if i % 3 == 0:
            s += 2 * f(a + i * h)
        else:
            s += 3 * f(a + i * h)
    result = (3 * h / 8) * s
    return result

a = float(input("Enter the lower limit a: "))
b = float(input("Enter the upper limit b: "))
n = int(input("Enter the number of subintervals n(multilple of 3) :"))

result = simpsonThreeEight(a, b, n)
print(f"\nApproximate value of the integral = {result: .6f}")