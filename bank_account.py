class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display_balance(self):
        print("Current Balance:", self.balance)


# Create Bank Account
account = BankAccount(5000)

# Display Initial Balance
account.display_balance()

# Deposit Money
account.deposit(2000)
account.display_balance()

# Withdraw Money
account.withdraw(3000)
account.display_balance()

# Try to Withdraw More Than Balance
account.withdraw(5000)
account.display_balance()