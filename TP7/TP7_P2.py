class Device:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def device_info(self):
        print(f"Brand: {self.brand}")
        print(f"Price: ${self.price:,.2f}")


class Computer(Device):
    def __init__(self, brand, price, processor, ram):
        super().__init__(brand, price)
        self.processor = processor
        self.ram = ram

    def device_info(self):
        super().device_info()
        print(f"Processor: {self.processor}")
        print(f"RAM: {self.ram} GB")


class Laptop(Computer):
    def __init__(self, brand, price, processor, ram, battery, weight):
        super().__init__(brand, price, processor, ram)
        self.battery = battery
        self.weight = weight

    def device_info(self):
        super().device_info()
        print(f"Battery: {self.battery} Wh")
        print(f"Weight: {self.weight} kg")


laptop = Laptop("Lenovo", 850, "Intel Core i5", 16, 57, 1.6)
laptop.device_info()