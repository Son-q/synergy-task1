import random

# задача 1 - найти сумму положительных и их количество

n = int(input("введите размер массива: "))
a = []
for i in range(n):
    a.append(int(input(f"a[{i}] = ")))

s = 0
k = 0
for x in a:
    if x > 0:
        s += x
        k += 1

print("сумма положительных:", s)
print("количество:", k)
