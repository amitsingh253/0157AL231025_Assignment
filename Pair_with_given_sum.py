n = int(input())
a = list(map(int, input().split()))
target = int(input())

found = 0

for i in range(n):
    for j in range(i + 1, n):
        if a[i] + a[j] == target:
            print(a[i], a[j])
            found = 1
            break
    if found == 1:
        break

if found == 0:
    print("No pair found")