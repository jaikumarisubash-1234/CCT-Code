n = int(input())

arr = []
for i in range(n):
    arr.append(int(input()))

count = 1  # First element is always counted
max_so_far = arr[0]

for i in range(1, n):
    if arr[i] > max_so_far:
        count += 1
        max_so_far = arr[i]

print(count)