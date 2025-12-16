balance = 0  # initial balance

while True:
    print("\n===== ATM MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        amount = float(input("Enter amount to deposit: "))
        if amount <= 0:
            print("Invalid amount! Please enter a positive value.")
            continue
        balance += amount
        print(f"Deposited ₹{amount:.2f}. Current Balance: ₹{balance:.2f}")

    elif choice == '2':
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount! Please enter a positive value.")
            continue
        if amount > balance:
            print("Insufficient balance! Transaction cancelled.")
            continue
        balance -= amount
        print(f"Withdrawn ₹{amount:.2f}. Remaining Balance: ₹{balance:.2f}")

    elif choice == '3':
        print(f"Your current balance is: ₹{balance:.2f}")

    elif choice == '4':
        print("Thank you for using the ATM. Goodbye!")
        break

    else:
        print("Invalid choice! Please select a valid option.")
