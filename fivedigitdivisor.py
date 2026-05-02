

number = int(input("Enter a five-digit integer: "))


divisor = 10000
for _ in range(5):
    digit = (number // divisor) % 10
    print(digit, end=' ' if _ < 4 else '')
    divisor //= 10
print()

