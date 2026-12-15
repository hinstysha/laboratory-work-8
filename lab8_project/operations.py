"""Простая арифметическая функция для pytest, HTTP-сервиса и CLI."""


def add_numbers(left: int, right: int) -> int:
    """Возвращает сумму двух целых чисел; bool и другие типы отклоняются."""
    for value in (left, right):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Оба аргумента должны быть целыми числами.")
    return left + right
