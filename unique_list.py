def unique(lst):
    freq = {}
    for item in lst:
        freq[item] = freq.get(item, 0) + 1

    unique_elements = [item for item, count in freq.items() if count == 1]
    return unique_elements


items = input("Enter elements separated by space: ").split()

result = unique(items)

print("Unique elements:", result)
