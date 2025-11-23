filename = input("Enter the file name: ")

try:
    with open(filename, "r") as file:
        for line in file:
            line = line.rstrip("\n")      
            print(line[::-1])             

except FileNotFoundError:
    print("File not found!")
