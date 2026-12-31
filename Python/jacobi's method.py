def jacobiMethod(a, b, x, tolerance, maxIterations):
    n = len(b)

    print("\nJacobi's Iterative Method")
    print(f"{'Iteration':>10}", end="")

    for i in range(n):
        print(f"{'x' + str(i + 1):>18}", end="")
    print(f"{'Error':>18}")

    for iteration in range(1, maxIterations + 1):
        newX = []

        for i in range(n):
            newX.append(0.0)

        for i in range(n):
            total = b[i]
            for j in range(n):
                if i != j:
                    total = total - a[i][j] * x[j]
            newX[i] = total / a[i][i]

        errorBound = 0

        for i in range(n):
            error = abs(newX[i] - x[i])
            if error > errorBound:
                errorBound = error
        print(f"{iteration:10d}", end="")

        for i in range(n):
            print(f"{newX[i]:18.12f}", end="")

        print(f"{errorBound:18.12f}")

        if errorBound < tolerance:
            print("\nOUTPUT:")
            for i in range(n):
                print(f"x{i + 1} = {newX[i]:.12f}")
            return newX

        x = newX.copy()

    print(f"\nMethod fails after {maxIterations} iterations")
    return None

a = [
    [10, 1, 1],
    [1, 10, 1],
    [1, 1, 10]
]
b = [12, 12, 12]
x = [0, 0, 0]
jacobiMethod(a, b, x, 0.001, 100)
