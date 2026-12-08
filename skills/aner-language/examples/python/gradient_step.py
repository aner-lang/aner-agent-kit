weight = 1.0
x, target = 2.0, 4.0
error = x * weight - target
print(error**2)
weight -= 0.125 * (2 * error * x)
print(weight)
print((x * weight - target) ** 2)
