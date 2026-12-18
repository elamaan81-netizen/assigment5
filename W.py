a = list(map(int, input().split()))
position = 0

for i in range(len(a)):
    if a[i] != 0:
        if i != position:
            a[position], a[i] = a[i], 0
        position += 1

print(*a)
