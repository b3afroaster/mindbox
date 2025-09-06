from .base import Shape
import math

class Triangle(Shape):
    def __init__(self, a, b, c):
        if not self.is_valid(a, b, c):
            raise ValueError("Невалидный треугольник")
        self.a = a
        self.b = b
        self.c = c

    def calculate_area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def is_right_angled(self):
        sides = sorted([self.a, self.b, self.c])
        return math.isclose(sides[0]**2 + sides[1]**2, sides[2]**2)

    def is_valid(self, a, b, c):
        return (a > 0 and b > 0 and c > 0 and
                a + b > c and
                a + c > b and
                b + c > a)