import math


class BankCustomer:
    def __init__(self, name, customer_id, balance=0):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if not customer_id.strip():
            raise ValueError("Customer ID cannot be empty.")
        if balance != 0:
            self.__validate_amount(balance)
        self.__name = name
        self.__customer_id = customer_id
        self.__balance = balance

    # Getters
    def get_name(self):
        return self.__name

    def get_customer_id(self):
        return self.__customer_id

    def get_balance(self):
        return self.__balance

    # Private helper used by all transactions
    def __validate_amount(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("Amount must be a number.")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be greater than zero.")

    def deposit(self, amount):
        self.__validate_amount(amount)
        self.__balance += amount

    def withdraw(self, amount):
        self.__validate_amount(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount

    def transfer(self, other, amount):
        if not isinstance(other, BankCustomer):
            raise ValueError("Recipient must be a bank customer.")
        if other.get_customer_id() == self.__customer_id:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)  # validates the amount and balance
        other.deposit(amount)

    def __str__(self):
        return (
            f"{self.__customer_id} | {self.__name} | "
            f"Balance: ${self.__balance:,.2f}"
        )


# Create three customers
sokha = BankCustomer("Sokha", "C001", 500)
dara = BankCustomer("Dara", "C002", 300)
maly = BankCustomer("Maly", "C003")
customers = [sokha, dara, maly]


def show_all(title):
    print(f"\n{title}")
    for customer in customers:
        print(customer)


show_all("Starting balances")

# Valid transactions
sokha.deposit(200)
dara.withdraw(50)
sokha.transfer(maly, 150)
show_all("After valid transactions")

# Invalid transactions
invalid_tests = [
    ("Negative deposit", lambda: sokha.deposit(-100)),
    ("Zero withdrawal", lambda: dara.withdraw(0)),
    ("Text amount", lambda: maly.deposit("50")),
    ("Overdraw", lambda: dara.withdraw(1000)),
    ("Transfer to self", lambda: sokha.transfer(sokha, 10)),
    ("Transfer too much", lambda: maly.transfer(dara, 999)),
]

print("\nInvalid transactions")
for label, action in invalid_tests:
    try:
        action()
    except ValueError as error:
        print(f"{label}: {error}")

show_all("Final balances (unchanged by errors)")