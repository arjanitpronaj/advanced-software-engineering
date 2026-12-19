from shape import Shape


class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    def calculateArea(self):
        return self.width * self.height

    def calculatePerimeter(self):
        return 2 * (self.width + self.height)
