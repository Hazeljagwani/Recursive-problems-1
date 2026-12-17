def flip_name(s):
    if len(s) == 1:
        return s
    return flip_name(s[1:]) + s[0]

h = input("Enter a word")
print(" flip_name('Code') =", flip_name(h))