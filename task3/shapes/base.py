from abc import ABC, abstractmethod
from math import pi
from typing import Type


class Shape(ABC):
    """Абстрактный базовый класс для геометрических фигур."""
    
    @abstractmethod
    def area(self) -> float:
        """Вычисляет площадь фигуры."""
        pass
    
    @abstractmethod
    def perimeter(self) -> float:
        """Вычисляет периметр фигуры."""
        pass
    
    def area_greater_than(self, other: 'Shape') -> bool:
        """Сравнивает площадь текущей фигуры с другой."""
        return self.area() > other.area()
    
    def area_less_than(self, other: 'Shape') -> bool:
        """Сравнивает площадь текущей фигуры с другой."""
        return self.area() < other.area()
    
    def perimeter_greater_than(self, other: 'Shape') -> bool:
        """Сравнивает периметр текущей фигуры с другой."""
        return self.perimeter() > other.perimeter()
    
    def perimeter_less_than(self, other: 'Shape') -> bool:
        """Сравнивает периметр текущей фигуры с другой."""
        return self.perimeter() < other.perimeter()
    
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"