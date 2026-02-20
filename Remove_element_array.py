n = int(input())
a = list(map(int, input().split()))
x = int(input())

b = []

for i in range(n):
    if a[i] != x:
        b.append(a[i])

for i in range(len(b)):
    print(b[i], end=" ")