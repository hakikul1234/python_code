def combine_lists(keys, values):
    result = dict(zip(keys, values))
    return result

names = ["Rahul", "shivam", "vivek"]
ages  = [21, 20, 19]

combined_dict = combine_lists(names, ages)

print("Combined Dictionary:")
print(combined_dict)
