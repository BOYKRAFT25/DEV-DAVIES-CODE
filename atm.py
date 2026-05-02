def main():
    print("n\WELCOME TO REN-BANK\n")

   
    try:
        balance = float(input("Enter your account balance: "))
    except ValueError:
        print("Invalid balance. Please enter a number.")
        return

   
    try:
        amount = float(input("Enter withdrawal amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    if amount <= 0:
        print("Amount must be greater than 0.")
        return

    
    if amount > balance:
        print("INSUFFICIENT FUND")
        return

    
    if amount > 50000:
        print("TRANSACTION LIMIT EXCEEDED")
        return

   
    balance -= amount
    print("TRANSACTION LIMIT APPROVED")
    print(f"New balance: {balance:.2f}")



if amount == balance:
        print("TRANSACTION APPROVED")
        return

balance == amount
    print("TRANSACTION LIMIT APPROVED")
    print(f"New balance: {balance:.2f}")


if __name__ == "__main__":
    main()