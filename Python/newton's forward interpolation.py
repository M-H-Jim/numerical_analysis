def putchar_n(c, n):
    print(c * n)


# --------------------------------------------------
# 1. Newton Forward Interpolation
# --------------------------------------------------

def newtonForwardInterpolation(x, y, value):
    n = len(x)

    h = x[1] - x[0]

    for i in range(1, n):
        if abs((x[i] - x[i - 1]) - h) > 1e-9:
            print("Newton Forward requires equally spaced x-values")
            return

    difference = [y.copy()]

    for i in range(1, n):
        current = []

        for j in range(len(difference[i - 1]) - 1):
            current.append(difference[i - 1][j + 1] - difference[i - 1][j])

        difference.append(current)

    print("\nNewton Forward Interpolation")
    putchar_n('-', 100)

    print(f"{'x':>10}", end="")

    for i in range(n):
        print(f"{'Delta^' + str(i) + 'y':>15}", end="")

    print()
    putchar_n('-', 100)

    for i in range(n):
        print(f"{x[i]:10.4f}", end="")

        for j in range(n - i):
            print(f"{difference[j][i]:15.4f}", end="")

        print()

    putchar_n('-', 100)

    u = (value - x[0]) / h
    result = difference[0][0]
    product = 1

    for i in range(1, n):
        product *= (u - (i - 1))
        result += (product / factorial(i)) * difference[i][0]

    print(f"u = {u:.6f}")
    print(f"OUTPUT: f({value}) = {result:.12f}")

def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# --------------------------------------------------
# Main
# --------------------------------------------------

x = [1, 3, 5, 7]
y = [2, 5, 17, 50]

value = 2

newtonForwardInterpolation(x, y, value)

