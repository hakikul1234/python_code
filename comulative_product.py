def cumulative_product(lst):
    result = []
    product = 1

    for num in lst:
        product *= num
        result.append(product)

    return result

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("Cumulative product:", cumulative_product(numbers))
