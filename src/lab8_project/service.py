"""Мини-микросервис FastAPI для сложения двух целых чисел."""

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

from lab8_project.operations import add_numbers


class SumRequest(BaseModel):
    """Описывает два целых аргумента HTTP-запроса без неявного приведения."""

    model_config = ConfigDict(extra="forbid")
    left: int = Field(strict=True)
    right: int = Field(strict=True)


class SumResponse(BaseModel):
    """Описывает JSON-ответ с результатом сложения."""

    result: int


def create_app() -> FastAPI:
    """Создаёт независимое HTTP-приложение с проверкой состояния и суммой."""
    application = FastAPI(
        title="Сервис сложения", version="0.1.0",
        description="Учебный мини-микросервис лабораторной работы № 8.",
    )

    @application.get("/health")
    def health() -> dict[str, str]:
        """Возвращает состояние работающего сервиса."""
        return {"status": "ok"}

    @application.post("/sum", response_model=SumResponse)
    def calculate_sum(payload: SumRequest) -> SumResponse:
        """Принимает JSON и возвращает сумму через общую функцию проекта."""
        return SumResponse(result=add_numbers(payload.left, payload.right))

    return application


app = create_app()


def main() -> None:
    """Запускает локальный HTTP-сервер без режима автоматической отладки."""
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
