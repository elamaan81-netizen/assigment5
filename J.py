heights = list(map(int, input().split()))
x = int(input())
position = 1

for height in heights:
    if height < x:
        break
    position += 1

print(position)
