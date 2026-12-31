def function(x, y):
    return x + y

def eulerMethod(x0, y0, target, h):
    print("\nEuler Method")

    print(f"{'n':>5} {'x':>15} {'y':>15} {'Slope':>15} {'Next y':>15}")

    i = 1
    x = x0
    y = y0

    while x < target - 1e-12:
        step = min(h, target - x)
        k1 = function(x, y)
        nextY = y + step * k1
        print(f"{i:5d} {x:15.6f} {y:15.12f} {k1:15.12f} {nextY:15.12f}")
        x += step
        y = nextY
        i += 1

    print(f"OUTPUT: y({target}) = {y:.12f}")
    return y

x0 = 0
y0 = 1
target = 0.3
h = 0.1

eulerMethod(x0, y0, target, h)