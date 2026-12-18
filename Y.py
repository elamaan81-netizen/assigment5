queens = []
attack = False

for _ in range(8):
    x, y = map(int, input().split())
    for row, col in queens:
        if x == row or y == col or abs(x - row) == abs(y - col):
            attack = True
    queens.append((x, y))

print("YES" if attack else "NO")
