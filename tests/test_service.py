"""Проверки HTTP-маршрутов микросервиса без запуска сетевого сервера."""

import pytest
from fastapi.testclient import TestClient

from lab8_project.service import create_app


@pytest.fixture
def client():
    """Предоставляет клиент отдельного приложения на время проверки."""
    with TestClient(create_app()) as test_client:
        yield test_client


def test_health(client) -> None:
    """Маршрут состояния возвращает HTTP 200 и ожидаемый JSON."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    "left, right, expected", [(7, 5, 12), (-5, 2, -3), (0, 0, 0)]
)
def test_sum(client, left: int, right: int, expected: int) -> None:
    """Сервис складывает целые числа и возвращает JSON-ответ."""
    response = client.post("/sum", json={"left": left, "right": right})
    assert response.status_code == 200
    assert response.json() == {"result": expected}


@pytest.mark.parametrize(
    "payload",
    [
        {"left": 1},
        {"left": 1.5, "right": 2},
        {"left": True, "right": 2},
        {"left": "1", "right": 2},
        {"left": 1, "right": 2, "extra": 3},
    ],
)
def test_invalid_payload(client, payload: dict) -> None:
    """Неполные, лишние и неверно типизированные данные дают HTTP 422."""
    assert client.post("/sum", json=payload).status_code == 422


def test_unknown_route(client) -> None:
    """Несуществующий URL возвращает HTTP 404."""
    assert client.get("/missing").status_code == 404


def test_wrong_method(client) -> None:
    """Маршрут сложения не принимает GET вместо POST."""
    assert client.get("/sum").status_code == 405
