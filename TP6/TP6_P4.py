class MobilePhone:
    def __init__(self, brand, model, battery=50):
        if not 0 <= battery <= 100:
            raise ValueError("Battery must be between 0 and 100.")
        self.__brand = brand
        self.__model = model
        self.__battery = battery

    # Getters
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    def charge(self, amount):
        if amount <= 0:
            raise ValueError("Charge amount must be greater than zero.")
        if self.__battery + amount > 100:
            raise ValueError(
                f"Cannot charge beyond 100%. You can add at most "
                f"{100 - self.__battery}%."
            )
        self.__battery += amount

    def use_battery(self, amount):
        if amount <= 0:
            raise ValueError("Usage amount must be greater than zero.")
        if amount > self.__battery:
            raise ValueError(
                f"Not enough battery: only {self.__battery}% left."
            )
        self.__battery -= amount

    def __str__(self):
        return f"{self.__brand} {self.__model} - Battery: {self.__battery}%"


phone = MobilePhone("Samsung", "Galaxy A55", 60)
print(phone)

# Valid operations
phone.charge(30)
print("After charging:", phone)

phone.use_battery(50)
print("After use:", phone)

# Invalid operations
try:
    phone.charge(80)
except ValueError as error:
    print("Error:", error)

try:
    phone.use_battery(90)
except ValueError as error:
    print("Error:", error)

print("Final:", phone)