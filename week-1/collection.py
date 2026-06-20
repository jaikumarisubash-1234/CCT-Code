s = input()
L = int(input())

max_a = 0

for i in range(0, len(s), L):
    substring = s[i:i + L]
    count_a = substring.count('a')

    if count_a > max_a:
        max_a = count_a

print(max_a)