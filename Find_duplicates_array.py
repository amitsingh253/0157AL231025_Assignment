n = int(input())
a = list(map(int, input().split()))

dup = []
found = 0

for i in range(n):
    for j in range(i + 1, n):
        if a[i] == a[j] and a[i] not in dup:
            dup.append(a[i])
            found = 1

if found == 0:
    print("No duplicates")
else:
    for i in range(len(dup)):
        print(dup[i], end=" ")