filename = input("Enter file name: ")

char_freq = {}

try:
    with open(filename, "r") as file:
        for line in file:
            for ch in line:
                if ch in char_freq:
                    char_freq[ch] += 1
                else:
                    char_freq[ch] = 1

    print("\nCharacter Frequency:")
    for ch, freq in char_freq.items():
        print(f"{repr(ch)} : {freq}")

except FileNotFoundError:
    print("File not found!")
