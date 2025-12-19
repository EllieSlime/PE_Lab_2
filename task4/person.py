from abc import ABC, abstractmethod
from typing import Optional


class Person(ABC):
    """Абстрактный базовый класс для человека."""
    
    def __init__(self, first_name: str, last_name: str, age: int):
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным")
        
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
    
    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"
    
    def print_info(self):
        """Выводит информацию о человеке."""
        print(f"ФИО: {self.full_name}")
        print(f"Возраст: {self.age}")
    
    @abstractmethod
    def calculate_scholarship(self) -> float:
        """Вычисляет размер стипендии."""
        pass
    
    def scholarship_greater_than(self, other: 'Person') -> bool:
        """Сравнивает стипендию с другим человеком."""
        return self.calculate_scholarship() > other.calculate_scholarship()
    
    def scholarship_less_than(self, other: 'Person') -> bool:
        """Сравнивает стипендию с другим человеком."""
        return self.calculate_scholarship() < other.calculate_scholarship()
    
    def print_scholarship(self):
        """Выводит размер стипендии."""
        scholarship = self.calculate_scholarship()
        print(f"Стипендия: {scholarship:.0f} руб.")


class Student(Person):
    """Класс студента."""
    
    def __init__(self, first_name: str, last_name: str, age: int, 
                 group_number: str, average_score: float):
        super().__init__(first_name, last_name, age)
        
        if not 0 <= average_score <= 5:
            raise ValueError("Средний балл должен быть от 0 до 5")
        
        self.group_number = group_number
        self.average_score = average_score
    
    def print_info(self):
        """Выводит информацию о студенте."""
        super().print_info()
        print(f"Группа: {self.group_number}")
        print(f"Средний балл: {self.average_score}")
    
    def calculate_scholarship(self) -> float:
        """Вычисляет стипендию студента."""
        if self.average_score == 5:
            return 6000
        elif 4 <= self.average_score < 5:
            return 4000
        else:
            return 0


class GraduateStudent(Person):
    """Класс аспиранта."""
    
    def __init__(self, first_name: str, last_name: str, age: int,
                 group_number: str, average_score: float, 
                 research_topic: Optional[str] = None):
        super().__init__(first_name, last_name, age)
        
        if not 0 <= average_score <= 5:
            raise ValueError("Средний балл должен быть от 0 до 5")
        
        self.group_number = group_number
        self.average_score = average_score
        self.research_topic = research_topic
    
    def print_info(self):
        """Выводит информацию об аспиранте."""
        super().print_info()
        print(f"Группа: {self.group_number}")
        print(f"Средний балл: {self.average_score}")
        if self.research_topic:
            print(f"Тема научной работы: {self.research_topic}")
    
    def calculate_scholarship(self) -> float:
        """Вычисляет стипендию аспиранта."""
        if self.average_score == 5:
            return 8000
        elif 4 <= self.average_score < 5:
            return 6000
        else:
            return 0