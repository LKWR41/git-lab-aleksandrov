import math

by = int(input("год рождения - "))
bm = int(input("месяц рождения - "))
y = int(input("текущий год - "))
m = int(input("текущий месяц - "))
age = y - by
if bm > m:
    age -= 1
print("возраст -", age)

x = float(input("x - "))
u = math.tan(x)
s = u + x

if s < -0.5:
    denominator = 7 * math.pi + x
    if denominator == 0:
        print("деление на ноль")
    else:
        y = (2 * u + 1)**2 / denominator
        print("y =", y)
elif s <= 0.001:
    y = math.cos(u)**2 - math.sin(u / 3)
    print("y =", y)
else:
    y = (math.log10(s) - math.exp(x)) / (3.5 * x)
    print("y =", y)
