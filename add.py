import sys

if len(sys.argv) != 3:
    print(" python add.py num1,num2")
    sys.exit()

num1 = float(sys.argv[1])
num2 = float(sys.argv[2])

result = num1 + num2

print("The sum is:", result)
