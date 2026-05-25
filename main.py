# 1. Take a single character input from the user
char = input("Enter a character: ")

# 2. Check if the character is an alphabet
if char.isalpha():
    print(char, "is an alphabet!")
else:
    print(char, "is not an alphabet.")