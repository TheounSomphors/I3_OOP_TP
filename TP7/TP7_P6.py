class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Error: Deposit must be greater than zero.")
            return
        self.balance += amount
        print(f"{self.owner} deposited ${amount:,.2f}.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Error: Withdrawal must be greater than zero.")
        elif amount > self.balance:
            print("Error: Insufficient balance.")
        else:
            self.balance -= amount
            print(f"{self.owner} withdrew ${amount:,.2f}.")


class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate  # percent per year

    def calculate_interest(self):
        return self.balance * self.interest_rate / 100


class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):  # overrides Account.withdraw()
        if amount <= 0:
            print("Error: Withdrawal must be greater than zero.")
        elif amount > self.balance + self.overdraft_limit:
            print("Error: Overdraft limit exceeded.")
        else:
            self.balance -= amount
            print(f"{self.owner} withdrew ${amount:,.2f}.")


print("--- Savings account ---")
savings = SavingsAccount("Sokha", 1000, 5)
savings.deposit(200)
savings.withdraw(100)
savings.withdraw(5000)  # should fail
print(f"Balance: ${savings.balance:,.2f}")
print(f"Yearly interest: ${savings.calculate_interest():,.2f}")

print("\n--- Current account ---")
current = CurrentAccount("Dara", 500, 300)
current.withdraw(700)  # allowed: uses the overdraft
current.withdraw(200)  # should fail
print(f"Balance: ${current.balance:,.2f}")
current.deposit(400)
print(f"Balance: ${current.balance:,.2f}")