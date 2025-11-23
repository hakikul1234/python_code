numbers = [4, 6, 2, 6, 7, 3, 6, 8, 2]   # You can change the list

mean = sum(numbers) / len(numbers)

numbers_sorted = sorted(numbers)
n = len(numbers_sorted)

if n % 2 == 1:
    median = numbers_sorted[n // 2]
else:
    median = (numbers_sorted[n//2 - 1] + numbers_sorted[n//2]) / 2

frequency = {}
for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

max_freq = max(frequency.values())

mode = [key for key, value in frequency.items() if value == max_freq]

print("Numbers:", numbers)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
