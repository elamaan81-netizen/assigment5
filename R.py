a = input().split()
k, value = input().split()
k = int(k)
a.append(value)

for i in range(len(a) - 1, k, -1):
    a[i] = a[i - 1]

a[k] = value
print(*a)
