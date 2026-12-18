n, k = map(int, input().split())
changes = [0] * (n + 1)

for _ in range(k):
    left, right = map(int, input().split())
    changes[left - 1] += 1
    changes[right] -= 1

pins = []
hits = 0
for i in range(n):
    hits += changes[i]
    pins.append("I" if hits == 0 else ".")

print("".join(pins))
