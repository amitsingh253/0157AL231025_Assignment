n = int(input())
a = list(map(int, input().split()))

total = n * (n + 1) // 2
s = 0

for i in range(len(a)):
    s = s + a[i]

print(total - s)