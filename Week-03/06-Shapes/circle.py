from math import pi

from shape import Shape


class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def calculateArea(self):
        return pi * self.radius ** 2

    def calculatePerimeter(self):
        return 2 * pi * self.radius
