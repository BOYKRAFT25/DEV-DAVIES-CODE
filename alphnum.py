

value = input("Enter a value: ")

letters = 0
digits = 0


for char in value:
    if char.isalpha():
        letters += 1
    elif char.isdigit():
        digits += 1


print("Number of letters:", letters)
print("Number of digits:", digits)
