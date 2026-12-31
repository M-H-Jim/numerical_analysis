def numericalDifferentiation(x, y, index):
    print("\nNumerical Differentiation")
    h = x[1] - x[0]
    if index <= 0 or index >= len(x) - 1:
        print("Central difference requires an interior point")
        return
    derivative = (y[index + 1] - y[index - 1]) / (2 * h)
    print(f"First Derivative at x = {x[index]}: {derivative:.12f}")
    return derivative

x = [0, 1, 2, 3, 4]
y = [1, 2, 5, 10, 17]

numericalDifferentiation(x, y, 2)
