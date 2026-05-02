
count = 0
total_sum = 0

while True:
    number = int(input("Enter a number: "))

    if number == 0:
        print("Program ended")
        break

    count += 1
    print(number)

for num in number:
    total_sum += num
	print("Sum:", total_sum)

print(f"You entered {count} numbers") 