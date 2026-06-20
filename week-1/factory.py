
n = int(input())

arr = []
for i in range(n):
    arr.append(int(input()))


result = []

for num in arr:
    if num != 0:
        result.append(num)

zero_count = n - len(result)

for i in range(zero_count):
    result.append(0)


print(*result)
