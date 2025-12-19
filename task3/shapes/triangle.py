from .base import Shape


class Triangle(Shape):
    """Класс треугольника."""
    
    def __init__(self, side_a: float, side_b: float, side_c: float):
        if any(side <= 0 for side in [side_a, side_b, side_c]):
            raise ValueError("Стороны треугольника должны быть положительными числами")
        
        # Проверка неравенства треугольника
        if (side_a + side_b <= side_c or 
            side_a + side_c <= side_b or 
            side_b + side_c <= side_a):
            raise ValueError("Треугольник с такими сторонами не существует")
        
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c
    
    def area(self) -> float:
        # Формула Герона
        s = self.perimeter() / 2
        return (s * (s - self.side_a) * (s - self.side_b) * (s - self.side_c)) ** 0.5
    
    def perimeter(self) -> float:
        return self.side_a + self.side_b + self.side_c