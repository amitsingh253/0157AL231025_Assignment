n = int(input())
a = list(map(int, input().split()))
k = int(input())

k = k % n
b = []

for i in range(n - k, n):
    b.append(a[i])

for i in range(0, n - k):
    b.append(a[i])

for i in range(n):
    print(b[i], end=" ")