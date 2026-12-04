def check_balance(balance):
    print("Current balance:", balance)

def deposit(balance, amount):
    if amount <= 0:
        print("Enter a positive amount.")
        return balance
    balance += amount
    print("Deposited. New balance:", balance)
    return balance


def withdraw(balance, amount):
    if amount <= 0:
        print("Enter a positive amount.")
        return balance
    if amount > balance:
        print("Insufficient balance.")
        return balance
    balance -= amount
    print("Withdrawn. New balance:", balance)
    return balance


def bank_app(balance=100000):
    while True:
        choice = input("\n1.Balance  2.Deposit  3.Withdraw  4.Exit: ")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            amt = int(input("Deposit amount: "))
            balance = deposit(balance, amt)
        elif choice == "3":
            amt = int(input("Withdraw amount: "))
            balance = withdraw(balance, amt)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


bank_app()