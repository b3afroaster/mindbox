from .base import Shape
import math

class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2