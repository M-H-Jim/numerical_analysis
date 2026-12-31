
def newtonDividedDifferenceInterpolation(x, y, value):
    n = len(x)

    difference = [y.copy()]

    for i in range(1, n):
        current = []

        for j in range(n - i):
            current.append(
                (difference[i - 1][j + 1] - difference[i - 1][j])
                / (x[j + i] - x[j])
            )

        difference.append(current)

    print("\nNewton Divided Difference Interpolation")
    print(f"{'x':>10} {'f(x)':>15}", end="")

    for i in range(1, n):
        print(f"{'DD ' + str(i):>15}", end="")

    print()

    for i in range(n):
        print(f"{x[i]:10.4f} {y[i]:15.4f}", end="")
        for j in range(1, n - i):
            print(f"{difference[j][i]:15.4f}", end="")
        print()

    result = difference[0][0]
    product = 1

    for i in range(1, n):
        product *= (value - x[i - 1])
        result += product * difference[i][0]

    print(f"OUTPUT: f({value}) = {result:.12f}")

x = [1, 2, 4, 7]
y = [2, 5, 17, 50]

value = 3

newtonDividedDifferenceInterpolation(x, y, value)
