# Function to show the current balance
def check_balance(balance):
    print("Your balance is:", balance)


# Function to deposit money; returns the updated balance
def deposit(balance):
    try:
        amount = int(input("Enter amount to deposit: "))
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        balance = balance + amount
        print("New balance:", balance)
    except ValueError as e:
        if "invalid literal" in str(e):
            print("Please enter a valid number")
        else:
            print("Invalid amount:", e)
    return balance


# Function to withdraw money; returns the updated balance
def withdraw(balance):
    try:
        amount = int(input("Enter amount to withdraw: "))
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        if amount > balance:
            raise ValueError("Insufficient balance")
        balance = balance - amount
        print("New balance:", balance)
    except ValueError as e:
        if "invalid literal" in str(e):
            print("Please enter a valid number")
        else:
            print("Transaction failed:", e)
    return balance


# Starting account balance
balance = 1000

# Loop keeps running until the user chooses Quit
try:
    while True:
        print("\n====== MAIN MENU ======")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Quit")
        print("=======================")

        choice = input("Enter choice (1/2/3/4): ")

        if choice == "4":
            print("Thank you for using the bank. Goodbye!")
            break

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = withdraw(balance)
        else:
            print("Invalid choice, please try again")

except (KeyboardInterrupt, EOFError):
    print("\nProgram interrupted. Goodbye!")

finally:
    print("Final balance:", balance)