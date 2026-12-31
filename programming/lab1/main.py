import math

t = float(input("t - "))
l = float(input("l - "))
r = 3 * t**2 + 3 * l**5 + 4.9
print("r =", r)

y = float(input("y - "))
f = float(input("f - "))
g = math.exp(2*y) + math.sin(f) / math.log(3.8*y + f)
print("g =", g)
