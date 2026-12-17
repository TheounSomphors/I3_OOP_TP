class Rectangle:
    def __init__(self, length, width):
        # The setters validate the starting values
        self.set_length(length)
        self.set_width(width)

    # Getters
    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    # Setters with validation
    def set_length(self, length):
        if length <= 0:
            raise ValueError("Length must be positive.")
        self.__length = length

    def set_width(self, width):
        if width <= 0:
            raise ValueError("Width must be positive.")
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def perimeter(self):
        return 2 * (self.__length + self.__width)

    def __str__(self):
        return f"Rectangle(length={self.__length}, width={self.__width})"


rectangle = Rectangle(8, 5)
print(rectangle)
print("Area:", rectangle.area())
print("Perimeter:", rectangle.perimeter())

# Valid update
rectangle.set_length(10)
print("\nAfter update:", rectangle)
print("Area:", rectangle.area())
print("Perimeter:", rectangle.perimeter())

# Invalid updates
print()
try:
    rectangle.set_width(0)
except ValueError as error:
    print("Error:", error)

try:
    rectangle.set_length(-3)
except ValueError as error:
    print("Error:", error)

print("Unchanged:", rectangle)