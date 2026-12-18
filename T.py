a = list(map(int, input().split()))
counts = {}

for x in a:
    counts[x] = counts.get(x, 0) + 1

print(*(x for x in a if counts[x] == 1))
