def dups(lst):
    seen = set()
    duplicates = set()

    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return list(duplicates)


numbers = input("Enter elements separated by space: ").split()

result = dups(numbers)

print("Duplicate elements:", result)
