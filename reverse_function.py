def reverse(lst):
    reversed_list = []
    for i in range(len(lst) - 1, -1, -1):
        reversed_list.append(lst[i])
    return reversed_list


items = input("Enter elements separated by space: ").split()

print("Reversed list:", reverse(items))
