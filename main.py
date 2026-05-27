from circle import Circle
from hexagon import Hexagon
from rectangle import Rectangle
from square import Square
from triangle import Traingle


def check_correct_input(num):
    if not (isinstance(num, int) and num > 0):
        print("Side must be greater than 0")
        return False
    return True


c = Circle(5)
h = Hexagon(6)
r = Rectangle(7, 7)
s = Square(9)
t = Traingle(10, 10, 10, 10, 10)
print(c)
print(h)
print(r)
print(s)
print(t)
