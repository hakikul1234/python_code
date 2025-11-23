def nearly_equal(a, b):
    if a == b:
        return False

    lenA, lenB = len(a), len(b)

    if abs(lenA - lenB) > 1:
        return False

    if lenA == lenB:
        diff = 0
        for x, y in zip(a, b):
            if x != y:
                diff += 1
                if diff > 1:
                    return False
        return diff == 1

    if lenA < lenB:
        a, b = b, a  

    i = j = 0
    diff_found = False
    while i < len(a) and j < len(b):
        if a[i] != b[j]:
            if diff_found:
                return False
            diff_found = True
            i += 1
        else:
            i += 1
            j += 1

    return True


str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if nearly_equal(str1, str2):
    print("The strings are nearly equal.")
else:
    print("The strings are NOT nearly equal.")
