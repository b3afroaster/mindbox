import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from square_lib import Circle, Triangle, AreaCalculator

def main():
    print("=== Библиотека для вычисления площадей ===\n")

    # Примеры
    circle = Circle(5)
    triangle = Triangle(3, 4, 5)

    print("Прямое создание:")
    print(f"Круг радиусом 5: {circle.calculate_area():.2f}")
    print(f"Треугольник 3-4-5: {triangle.calculate_area():.2f}")
    print(f"Прямоугольный треугольник: {triangle.is_right_angled()}")

    print("\nЧерез калькулятор:")
    calc_circle = AreaCalculator.create_circle(10)
    calc_triangle = AreaCalculator.create_triangle(5, 12, 13)

    print(f"Круг радиусом 10: {AreaCalculator.calculate_area(calc_circle):.2f}")
    print(f"Треугольник 5-12-13: {AreaCalculator.calculate_area(calc_triangle):.2f}")
    print(f"Прямоугольный треугольник: {calc_triangle.is_right_angled()}")

if __name__ == "__main__":
    main()