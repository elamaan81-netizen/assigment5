a = list(map(int, input().split()))
counts = {}
pairs = 0

for x in a:
    previous = counts.get(x, 0)
    pairs += previous
    counts[x] = previous + 1

print(pairs)
