import pytest
import os
import sys

# Добавляем пути к модулям
sys.path.extend(['task1', 'task2', 'task3', 'task4', 'task5'])

from task1.palindrome import is_palindrome
from task2.filter_strings import filter_strings
from task3.shapes import Square, Rectangle, Triangle, Circle
from task4.person import Student, GraduateStudent
from task5.decorator import timer_decorator


class TestPalindrome:
    """Тесты для задачи 1."""
    
    def test_palindrome_true(self):
        assert is_palindrome("racecar") == True
        assert is_palindrome("А роза упала на лапу Азора") == True
        assert is_palindrome("12321") == True
    
    def test_palindrome_false(self):
        assert is_palindrome("hello") == False
        assert is_palindrome("not a palindrome") == False


class TestFilterStrings:
    """Тесты для задачи 2."""
    
    def setup_method(self):
        self.strings = ["apple", "banana", "apricot", "cherry", "blue berry"]
    
    def test_no_spaces(self):
        result = filter_strings(lambda s: ' ' not in s, self.strings)
        assert result == ["apple", "banana", "apricot", "cherry"]
    
    def test_not_start_with_a(self):
        result = filter_strings(lambda s: not s.lower().startswith('a'), self.strings)
        assert result == ["banana", "cherry", "blue berry"]
    
    def test_length_ge_5(self):
        result = filter_strings(lambda s: len(s) >= 5, self.strings)
        assert result == ["apple", "banana", "apricot", "cherry", "blue berry"]


class TestShapes:
    """Тесты для задачи 3."""
    
    def test_square(self):
        square = Square(5)
        assert square.area() == 25
        assert square.perimeter() == 20
    
    def test_rectangle(self):
        rect = Rectangle(4, 6)
        assert rect.area() == 24
        assert rect.perimeter() == 20
    
    def test_triangle(self):
        triangle = Triangle(3, 4, 5)
        assert triangle.area() == 6
        assert triangle.perimeter() == 12
    
    def test_circle(self):
        circle = Circle(3)
        assert pytest.approx(circle.area(), 0.01) == 28.27
        assert pytest.approx(circle.perimeter(), 0.01) == 18.85
    
    def test_comparison(self):
        square = Square(5)
        circle = Circle(3)
        
        assert square.area_greater_than(circle) == True
        assert circle.area_less_than(square) == True


class TestStudents:
    """Тесты для задачи 4."""
    
    def test_student_scholarship(self):
        student1 = Student("Иван", "Иванов", 20, "ГР-01", 5.0)
        student2 = Student("Петр", "Петров", 21, "ГР-02", 4.5)
        student3 = Student("Сидор", "Сидоров", 22, "ГР-03", 3.0)
        
        assert student1.calculate_scholarship() == 6000
        assert student2.calculate_scholarship() == 4000
        assert student3.calculate_scholarship() == 0
    
    def test_graduate_student_scholarship(self):
        grad1 = GraduateStudent("Анна", "Смирнова", 25, "АСП-01", 5.0)
        grad2 = GraduateStudent("Мария", "Кузнецова", 26, "АСП-02", 4.7)
        
        assert grad1.calculate_scholarship() == 8000
        assert grad2.calculate_scholarship() == 6000
    
    def test_comparison(self):
        student = Student("Иван", "Иванов", 20, "ГР-01", 5.0)
        grad = GraduateStudent("Анна", "Смирнова", 25, "АСП-01", 5.0)
        
        assert grad.scholarship_greater_than(student) == True
        assert student.scholarship_less_than(grad) == True


class TestDecorator:
    """Тесты для задачи 5."""
    
    def test_timer_decorator(self):
        @timer_decorator
        def test_func():
            return 42
        
        result = test_func()
        assert result == 42


if __name__ == "__main__":
    pytest.main([__file__, "-v"])