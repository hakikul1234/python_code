gcd = lambda a, b: a if b == 0 else gcd(b, a % b)
lcm = lambda a, b: (a * b) // gcd(a, b)

# ---- Main Program ----
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("GCD:", gcd(a, b))
print("LCM:", lcm(a, b))
