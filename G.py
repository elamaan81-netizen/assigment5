a = list(map(int, input().split()))
best = 0

for i in range(1, len(a)):
    if a[i] > a[best]:
        best = i

print(a[best], best)
