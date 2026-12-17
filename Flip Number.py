def flip_number(num):
    if num // 10 == 0:
        return num
    last = num % 10 
    rest = flip_number(num // 10)
    return last * pow(10, len(str(rest))) + rest

n = int(input("Enter a number"))

print(" flip_number =", flip_number(n))
print(" flip_number(456) =", flip_number(456))
