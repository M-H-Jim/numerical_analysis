def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def newtonBackwardInterpolation(x, y, value):
    n = len(x)
    h = x[1] - x[0]

    for i in range(1, n):
        if abs((x[i] - x[i - 1]) - h) > 1e-9:
            raise ValueError("equally spaced x-values required")

    difference = [y.copy()]

    for i in range(1, n):
        c = []
        for j in range(len(difference[i - 1]) - 1):
            c.append(difference[i - 1][j + 1] - difference[i - 1][j])

        difference.append(c)

    print("\nNewton Backward Interpolation")
    print(f"{'x':>10}", end="")

    for i in range(n):
        print(f"{'∇^' + str(i) + 'y':>15}", end="")
    print()

    for i in range(n):
        print(f"{x[i]:10.4f}", end="")
        for j in range(n - i):
            print(f"{difference[j][i]:15.4f}", end="")
        print()

    u = (value - x[n - 1]) / h
    result = difference[0][n - 1]
    product = 1

    for i in range(1, n):
        product *= (u + (i - 1))
        result += (product / factorial(i)) * difference[i][n - i - 1]

    print(f"u = {u:.6f}")
    print(f"OUTPUT: f({value}) = {result:.12f}")

x = [1, 3, 5, 7]
y = [2, 5, 17, 50]
value = 6
newtonBackwardInterpolation(x, y, value)