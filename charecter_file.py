filename = input("Enter the file name: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()

        num_lines = len(lines)
        num_words = 0
        num_chars = 0

        for line in lines:
            num_chars += len(line)
            num_words += len(line.split())

        print("Number of lines:", num_lines)
        print("Number of words:", num_words)
        print("Number of characters:", num_chars)

except FileNotFoundError:
    print("File not found!")
