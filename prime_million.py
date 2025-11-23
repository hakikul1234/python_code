limit = 2000000
sieve = [True] * limit
sieve[0] = sieve[1] = False

for i in range(2, int(limit**0.5) + 1):
    if sieve[i]:
        for j in range(i*i, limit, i):
            sieve[j] = False

total_sum = sum(i for i in range(limit) if sieve[i])

print("Sum of all primes below two million:", total_sum)


a, b = 1, 2

print("Fibonacci sequence:")
for _ in range(10):
    print(a, end=" ")
    a, b = b, a + b
