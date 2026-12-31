def gaussianEliminationMethod(a, b):
    n = len(b)

    matrix = []

    for i in range(n):
        row = []
        for j in range(n):
            row.append(a[i][j])
        matrix.append(row)
    result = b.copy()

    print("\nGaussian Elimination Method")

    for i in range(n):
        pivot = i

        for j in range(i + 1, n):
            if abs(matrix[j][i]) > abs(matrix[pivot][i]):
                pivot = j

        if abs(matrix[pivot][i]) < 1e-12:
            print("No unique solution exists.")
            return

        matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
        result[i], result[pivot] = result[pivot], result[i]

        for j in range(i + 1, n):
            factor = matrix[j][i] / matrix[i][i]
            for k in range(i, n):
                matrix[j][k] = matrix[j][k] - factor * matrix[i][k]
            result[j] = result[j] - factor * result[i]

    x = []

    for i in range(n):
        x.append(0.0)

    for i in range(n - 1, -1, -1):
        total = result[i]
        for j in range(i + 1, n):
            total = total - matrix[i][j] * x[j]
        x[i] = total / matrix[i][i]

    print("\nOUTPUT:")

    for i in range(n):
        print(f"x{i + 1} = {x[i]:.12f}")

    return x

a = [
    [2, 1, 1],
    [1, 3, 2],
    [1, 2, 3]
]
b = [7, 13, 14]

gaussianEliminationMethod(a, b)
