def find_largest(lst):
    largest = lst[0]
    for item in lst:
        if item > largest:
            largest = item
    return largest

print("Largest element:", find_largest([12, 45, 7, 89, 23]))