def count_case(s):
    upper = sum(1 for c in s if c.isupper())
    lower = sum(1 for c in s if c.islower())
    return upper, lower

u, l = count_case("Python Programming")
print(f"Uppercase: {u}, Lowercase: {l}")