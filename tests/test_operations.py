"""Проверки функции сложения с помощью pytest."""

import pytest

from lab8_project.operations import add_numbers


@pytest.mark.parametrize(
    "left, right, expected",
    [(2, 3, 5), (-2, -3, -5), (-2, 3, 1), (0, 0, 0), (10, 0, 10)],
)
def test_add_numbers(left: int, right: int, expected: int) -> None:
    """Сложение корректно для положительных, отрицательных чисел и нуля."""
    assert add_numbers(left, right) == expected


@pytest.mark.parametrize(
    "left, right", [("1", 2), (1, 2.5), (True, 1), (None, 2)]
)
def test_invalid_types(left, right) -> None:
    """Неподдерживаемые типы приводят к понятной ошибке."""
    with pytest.raises(TypeError):
        add_numbers(left, right)
