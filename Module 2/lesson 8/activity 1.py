balance = 1000
while True:
    print("\n---ATM Menu---")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice:")

    if choice == "1":
        print("Current balance:", balance)
    elif choice == "2":
        amount = float(input("Enter the amount:"))
        balance += amount
        print("Deposit Successful")
        print("New balance", balance)

    elif choice == "3":
        amount = float(input("Enter the amount:"))
        if amount > balance:
            print("Insufficient funds!")
        else:
            balance = balance - amount
            print("Withdraw successful")
            print("New balance",balance)
    elif choice == "4":
        print("Thank you for using ATM")
        break
    else:
        print("Invalid option. Try again")