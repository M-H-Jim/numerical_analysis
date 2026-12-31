def function(x, y):
    return x + y

def rk4Method(x0, y0, target, h):
    print("\nRK Method of Order 4 (Classical RK4)")
    print(f"{'n':>5} {'x':>12} {'y':>15} {'k1':>12} {'k2':>12} {'k3':>12} {'k4':>12} {'Next y':>15}")

    i = 1
    x = x0
    y = y0

    while x < target - 1e-12:
        step = min(h, target - x)

        k1 = function(x, y)
        k2 = function(x + step / 2, y + (step / 2) * k1)
        k3 = function(x + step / 2, y + (step / 2) * k2)
        k4 = function(x + step, y + step * k3)

        nextY = y + (step / 6) * (k1 + 2 * k2 + 2 * k3 + k4)

        print(f"{i:5d} {x:12.6f} {y:15.12f} {k1:12.6f} {k2:12.6f} {k3:12.6f} {k4:12.6f} {nextY:15.12f}")

        x += step
        y = nextY
        i += 1

    print(f"OUTPUT: y({target}) = {y:.12f}")
    return y


x0 = 0
y0 = 1
target = 0.2
h = 0.1

rk4Method(x0, y0, target, h)
