a = list(map(int, input().split()))
print(min((x for x in a if x % 2 != 0), default=0))
