a = list(map(int, input().split()))
counts = {}

for x in a:
    counts[x] = counts.get(x, 0) + 1

print(max(counts, key=counts.get))
