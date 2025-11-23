birthdays = {
    "Rahul": "15-08-2003",
    "Madiha": "20-04-2004",
    "sanju": "05-11-2004"
}
name = input("Enter a name to find the birthday: ")

if name in birthdays:
    bday = birthdays[name]
    parts = bday.split("-")    
    print("\nBirthday found!")
    print("Day:", parts[0])
    print("Month:", parts[1])
    print("Year:", parts[2])
    new_format = "/".join(parts)
    print("Birthday in new format:", new_format)

else:
    print("Name not found in birthday dictionary.")
