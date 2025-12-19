from .base import Shape


class Square(Shape):
    """Класс квадрата."""
    
    def __init__(self, side: float):
        if side <= 0:
            raise ValueError("Сторона квадрата должна быть положительным числом")
        self.side = side
    
    def area(self) -> float:
        return self.side ** 2
    
    def perimeter(self) -> float:
        return 4 * self.side