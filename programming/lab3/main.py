by = int(input("год рождения - "))
bm = int(input("месяц рождения - "))
y = int(input("текущий год - "))
m = int(input("текущий месяц - "))
age = y - by
if bm > m:
    age -= 1
print("возраст -", age)
