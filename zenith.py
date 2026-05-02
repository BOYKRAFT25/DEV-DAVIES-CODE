def main():
    balance = 50,000,000.0  # Default starting balance

    # Language messages dictionary
    languages = {
        1: {
            "name": "ENGLISH",
            "menu": "1. Withdraw\n2. Transfer\n3. Deposit\n4. Check Balance\n5. Exit",
            "choose": "Choose option: ",
            "withdraw": "Enter withdrawal amount: ",
            "deposit": "Enter deposit amount: ",
            "transfer": "Enter transfer amount: ",
            "receiver": "Enter recipient account: ",
            "balance": "Your balance is: ",
            "insufficient": "INSUFFICIENT FUND",
            "limit": "TRANSACTION LIMIT EXCEEDED",
            "success": "TRANSACTION SUCCESSFUL",
            "invalid": "Invalid input"
        },
        2: {  # Yoruba (basic translation)
            "name": "YORUBA",
            "menu": "1. Yọ owo\n2. Gbe owo\n3. Fi owo kun\n4. Wo iye owo\n5. Jade",
            "choose": "Yan aṣayan: ",
            "withdraw": "Tẹ iye owo yọ: ",
            "deposit": "Tẹ iye owo fi kun: ",
            "transfer": "Tẹ iye owo gbigbe: ",
            "receiver": "Tẹ nọmba akanti: ",
            "balance": "Iye owo rẹ ni: ",
            "insufficient": "Ko si owo to",
            "limit": "O ti kọja opin",
            "success": "Iṣẹ ti ṣaṣeyọri",
            "invalid": "Aṣiṣe"
        },
        3: {  # Hausa
            "name": "HAUSA",
            "menu": "1. Cire kudi\n2. Tura kudi\n3. Saka kudi\n4. Duba balance\n5. Fita",
            "choose": "Zabi: ",
            "withdraw": "Shigar da adadin cirewa: ",
            "deposit": "Shigar da adadin saka: ",
            "transfer": "Shigar da adadin turawa: ",
            "receiver": "Shigar da asusun mai karba: ",
            "balance": "Adadin kudin ka: ",
            "insufficient": "Babu isasshen kudi",
            "limit": "Ka wuce iyaka",
            "success": "An yi nasara",
            "invalid": "Kuskure"
        },
        4: {  # Igbo
            "name": "IGBO",
            "menu": "1. Wepu ego\n2. Zipu ego\n3. Tinye ego\n4. Lelee ego\n5. Pụọ",
            "choose": "Họrọ nhọrọ: ",
            "withdraw": "Tinye ego ịchọrọ iwepu: ",
            "deposit": "Tinye ego itinye: ",
            "transfer": "Tinye ego izipu: ",
            "receiver": "Tinye akaụntụ onye nnata: ",
            "balance": "Ego gị bụ: ",
            "insufficient": "Enweghị ego zuru ezu",
            "limit": "Ị gafere oke",
            "success": "Ọ gara nke ọma",
            "invalid": "Njehie"
        }
    }

    print("""
WELCOME KRAFT BANK
SELECT PREFERRED LANGUAGE

1. English
2. Yoruba
3. Hausa
4. Igbo
5. Exit
""")

def withdraw(balance):
    try:
        amount = float(input("Enter withdrawal amount: "))
    except ValueError:
        print("Invalid input")
        return balance

    if amount > balance:
        print("INSUFFICIENT FUND")

    elif amount > 1_000_000:
        print("TRANSACTION LIMIT EXCEEDED")

    elif amount <= 0:
        print("Invalid amount")

    else:
        balance -= amount
        print("TRANSACTION APPROVED")
        print(f"New Balance: {balance:.2f}")

    return balance


def deposit(balance):
    try:
        amount = float(input("Enter deposit amount: "))
    except ValueError:
        print("Invalid input")
        return balance

    if amount <= 0:
        print("Invalid amount")
    else:
        balance += amount
        print("DEPOSIT SUCCESSFUL")
        print(f"New Balance: {balance:.2f}")

    return balance


def transfer(balance):
    receiver = input("Enter recipient account: ")

    try:
        amount = float(input("Enter transfer amount: "))
    except ValueError:
        print("Invalid input")
        return balance

    if amount > balance:
        print("INSUFFICIENT FUND")

    elif amount > 1_000_000:
        print("TRANSACTION LIMIT EXCEEDED")

    elif amount <= 0:
        print("Invalid amount")

    else:
        balance -= amount
        print(f"TRANSFER TO {receiver} SUCCESSFUL")
        print(f"New Balance: {balance:.2f}")

    return balance


def check_balance(balance):
    print(f"Your Account Balance is: {balance:.2f}")


def main():
    balance = 50000000.0  # Starting balance

    while True:
        print("""
WELCOME KRAFTWEALTH BANK

1. Withdraw
2. Transfer
3. Deposit
4. Check Balance
5. Exit
""")

        try:
            choice = int(input("Choose option: "))
        except ValueError:
            print("Invalid input")
            continue

        if choice == 1:
            balance = withdraw(balance)

        elif choice == 2:
            balance = transfer(balance)

        elif choice == 3:
            balance = deposit(balance)

        elif choice == 4:
            check_balance(balance)

        elif choice == 5:
            print("Thank you for banking with KRAFTWEALTH")
            break

        else:
            print("Invalid selection")


if __name__ == "__main__":
    main()