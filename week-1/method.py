n = int(input())
r = int(input())

if r == 0:
    print(0)
else:
    digit_sum = sum(int(d) for d in str(n))
    
    total = digit_sum * r

    while total >= 10:
        total = sum(int(d) for d in str(total))

    print(total)