class Product:
    def __init__(self, name, price, quantity):
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    # Getters
    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def add_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity to add must be greater than zero.")
        self.__quantity += quantity

    def remove_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity to remove must be greater than zero.")
        if quantity > self.__quantity:
            raise ValueError(
                f"Not enough stock: only {self.__quantity} available."
            )
        self.__quantity -= quantity

    def total_value(self):
        return self.__price * self.__quantity

    def __str__(self):
        return (
            f"{self.__name}: ${self.__price:,.2f} x {self.__quantity} "
            f"= ${self.total_value():,.2f}"
        )


# Create three products
laptop = Product("Laptop", 650, 10)
mouse = Product("Mouse", 12.5, 50)
keyboard = Product("Keyboard", 25, 30)

for product in (laptop, mouse, keyboard):
    print(product)

# Valid operations
laptop.add_stock(5)
mouse.remove_stock(20)
print("\nAfter updates:")
print(laptop)
print(mouse)

# Invalid operations
print()
try:
    keyboard.remove_stock(100)
except ValueError as error:
    print("Error:", error)

try:
    keyboard.add_stock(-5)
except ValueError as error:
    print("Error:", error)

print(keyboard)