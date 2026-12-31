a = float(input("a - "))
b = float(input("b - "))
c = float(input("c - "))
v = a * b * c
s = 2 * (a * b + b * c + a * c)
print("объём -", v)
print("площадь поверхности -", s)

k = int(input("количество секунд - "))
h = k // 3600
m = k % 3600 // 60
s = k % 60
print("часы -", h, "минуты -", m, "секунды -", s)
