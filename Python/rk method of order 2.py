def function(x, y):
    return x + y
def rk2Method(x0, y0, target, h):
    print("\nRK Method of Order 2 (Midpoint)")
    print(f"{'n':>5} {'x':>15} {'y':>15} {'k1':>15} {'k2':>15} {'Next y':>15}")

    i = 1
    x = x0
    y = y0

    while x < target - 1e-12:
        step = min(h, target - x)

        k1 = function(x, y)
        k2 = function(x + step / 2, y + (step / 2) * k1)
        nextY = y + step * k2

        print(f"{i:5d} {x:15.6f} {y:15.12f} {k1:15.12f} {k2:15.12f} {nextY:15.12f}")

        x += step
        y = nextY
        i += 1

    print(f"OUTPUT: y({target}) = {y:.12f}")
    return y

x0 = 0
y0 = 1
target = 0.2
h = 0.1

rk2Method(x0, y0, target, h)