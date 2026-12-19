from circle import Circle
from rectangle import Rectangle
from square import Square

shapes = [Rectangle("red", 4, 3), Square("blue", 5), Circle("green", 2)]

for shape in shapes:
    print(type(shape).__name__, shape.color,
          round(shape.calculateArea(), 2), round(shape.calculatePerimeter(), 2))
