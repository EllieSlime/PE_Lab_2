from typing import List, Callable


def filter_strings(filter_func: Callable[[str], bool], strings: List[str]) -> List[str]:
    """
    Фильтрует список строк с использованием переданной функции-фильтра.
    
    Args:
        filter_func (Callable): Функция-фильтр, возвращающая bool
        strings (List[str]): Список строк для фильтрации
        
    Returns:
        List[str]: Отфильтрованный список строк
    """
    return [s for s in strings if filter_func(s)]


def main():
    strings = [
        "apple",
        "banana",
        "apricot",
        "cherry",
        "blue berry",
        "kiwi",
        "ananas"
    ]
    
    # Лямбда-функции для фильтрации
    filters = {
        "Без пробелов": lambda s: ' ' not in s,
        "Не начинается с 'a'": lambda s: not s.lower().startswith('a'),
        "Длина >= 5": lambda s: len(s) >= 5
    }
    
    for filter_name, filter_func in filters.items():
        filtered = filter_strings(filter_func, strings)
        print(f"{filter_name}: {filtered}")


if __name__ == "__main__":
    main()