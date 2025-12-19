def is_palindrome(text: str) -> bool:
    """
    Проверяет, является ли строка палиндромом.
    
    Args:
        text (str): Входная строка
        
    Returns:
        bool: True если строка палиндром, иначе False
        
    Examples:
        >>> is_palindrome("А роза упала на лапу Азора")
        True
        >>> is_palindrome("hello")
        False
    """
    # Приводим к нижнему регистру и удаляем пробелы и знаки препинания
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    # Примеры использования
    test_cases = [
        "А роза упала на лапу Азора",
        "racecar",
        "hello",
        "12321",
        "not a palindrome"
    ]
    
    for test in test_cases:
        result = is_palindrome(test)
        print(f"'{test}': {result}")