class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def check_balance(self):
        print(f"Current balance: {self.balance}")

name = input("Enter account owner's name: ")
acct = BankAccount(name)

while True:
    print("\n Choose an option: \n 1. Deposit \n 2. Withdraw \n 3. Check Balance \n 4. Exit")
    choice = input("Enter choice (1-4): ")

    if choice == '1':
        amount = float(input("Enter amount to deposit: "))
        acct.deposit(amount)
    elif choice == '2':
        amount = float(input("Enter amount to withdraw: "))
        acct.withdraw(amount)
    elif choice == '3':
        acct.check_balance()
    elif choice == '4':
        print("Exiting...")
        break 
    else:
        print("Invalid choice. Please try again.")
        