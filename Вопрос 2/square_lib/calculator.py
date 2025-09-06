from .shapes.base import Shape

class AreaCalculator:
    @staticmethod
    def calculate_area(shape: Shape):
        return shape.calculate_area()

    @staticmethod
    def create_circle(radius):
        from .shapes.circle import Circle
        return Circle(radius)

    @staticmethod
    def create_triangle(a, b, c):
        from .shapes.triangle import Triangle
        return Triangle(a, b, c)