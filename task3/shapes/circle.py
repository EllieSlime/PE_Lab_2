from math import pi
from .base import Shape


class Circle(Shape):
    """Класс круга."""
    
    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Радиус круга должен быть положительным числом")
        self.radius = radius
    
    def area(self) -> float:
        return pi * self.radius ** 2
    
    def perimeter(self) -> float:
        return 2 * pi * self.radius