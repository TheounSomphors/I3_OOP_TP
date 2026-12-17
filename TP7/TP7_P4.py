import math


class Shape:
    def area(self):
        raise NotImplementedError("Each shape must define its own area().")


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


shapes = [Rectangle(8, 5), Circle(3), Triangle(6, 4)]

for shape in shapes:
    print(f"{type(shape).__name__} area: {shape.area():.2f}")