
n = int(input())


mask = 0
temp = n

while temp > 0:
    mask = (mask << 1) | 1
    temp = temp >> 1


result = n ^ mask


print(result)