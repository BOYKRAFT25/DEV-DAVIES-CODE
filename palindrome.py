
numbers = input("Enter a set of numbers: ")

reversed_numbers = ""

for i in numbers:
    reversed_numbers = i + reversed_numbers

if numbers == reversed_numbers:
    print("Number is a palindrome")

else:
    print("Number is not a palindrome")

