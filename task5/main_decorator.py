import os
import time
from functools import wraps
from typing import Callable, Any


def timer_decorator(func: Callable) -> Callable:
    """
    Декоратор для измерения времени выполнения функции.
    
    Args:
        func (Callable): Функция для декорирования
        
    Returns:
        Callable: Декорированная функция
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        print(f"Функция '{func.__name__}' выполнилась за {execution_time:.6f} секунд")
        
        return result
    return wrapper


@timer_decorator
def sum_numbers(a: int, b: int) -> int:
    """Суммирует два числа и выводит результат."""
    result = a + b
    print(f"Сумма {a} + {b} = {result}")
    return result


@timer_decorator
def process_file(input_file: str = "input.txt", output_file: str = "output.txt") -> None:
    """
    Читает два числа из файла, вычисляет их сумму и записывает результат в файл.
    
    Args:
        input_file (str): Имя входного файла
        output_file (str): Имя выходного файла
    """
    try:
        # Читаем все содержимое файла
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read().strip()  # Читаем и убираем лишние пробелы
        
        # Разбиваем на строки и фильтруем пустые
        lines = [line.strip() for line in content.split('\n') if line.strip()]
        
        if len(lines) < 2:
            raise ValueError(f"Файл {input_file} должен содержать минимум 2 числа")
        
        # Преобразуем строки в числа
        a = int(lines[0])
        b = int(lines[1])
        
        result = a + b
        
        # Записываем результат в выходной файл
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Сумма чисел {a} и {b} равна {result}")
        
        print(f"Результат записан в файл '{output_file}'")
        
    except FileNotFoundError:
        print(f"Файл '{input_file}' не найден. Создайте файл input.txt с двумя числами.")
    except ValueError as e:
        print(f"Ошибка при обработке файла: {e}")


def ensure_input_file_exists():
    """Проверяет наличие файла input.txt, если его нет - создает с примером."""
    if not os.path.exists("input.txt"):
        print("Файл input.txt не найден. Создаю пример файла...")
        with open("input.txt", "w", encoding='utf-8') as f:
            f.write("10\n")
            f.write("20\n")
        print("Создан файл input.txt с содержимым:")
        print("10")
        print("20")
    else:
        print("Файл input.txt уже существует. Используется существующий файл.")


def main():
    print("=== Тест декоратора ===")
    
    # Убеждаемся, что файл input.txt существует
    ensure_input_file_exists()
    
    # Тест 1: Функция суммирования
    print("\n1. Тест функции sum_numbers:")
    sum_numbers(100, 200)
    
    # Тест 2: Функция обработки файла
    print("\n2. Тест функции process_file:")
    process_file()
    
    # Читаем и выводим результат из output.txt
    print("\n3. Проверка содержимого output.txt:")
    try:
        with open("output.txt", "r", encoding='utf-8') as f:
            content = f.read()
            print(f"Содержимое output.txt: {content}")
    except FileNotFoundError:
        print("Файл output.txt не найден")


if __name__ == "__main__":
    main()