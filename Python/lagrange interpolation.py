def lagrangeInterpolation(x, y, value):
    n = len(x)
    result = 0

    print("\nLagrange Interpolation")

    for i in range(n):
        product = 1
        for j in range(n):
            if i != j:
                product *= (value - x[j]) / (x[i] - x[j])
        result += y[i] * product
        print(f"L{i}({value}) = {product:.12f}")
    print(f"OUTPUT: f({value}) = {result:.12f}")

x = [1, 2, 4, 7]
y = [2, 5, 17, 50]

value = 3
lagrangeInterpolation(x, y, value)