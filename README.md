Хандак Андрей Александрович, группа 221341, Лабораторная работа №8, вариант 1

## Описание

Выполнение лабораторной работы № 8 «Экосистемы Python, их использование».

Цель — освоить Poetry, зависимости проекта, pytest, структуру `src`, простой HTTP-сервис FastAPI и CLI-утилиту.

Вариант 1: средняя сложность — задания **1, 3, 5**; повышенная сложность — задания **1, 4**.

Задания объединены в один проект: арифметическая функция используется в тестах, микросервисе и CLI. В отличие от предыдущих лабораторных, здесь Poetry и pytest явно входят в условия варианта. Ручное создание окружения через `python -m venv` не требуется: Poetry управляет окружением автоматически.

## Требования и подготовка

Python 3.9 или выше. Установите Poetry:

```bash
python -m pip install poetry==2.2.1
python -m poetry --version
```

Из папки проекта установите пакет и зависимости:

```bash
python -m poetry install
python -m poetry check
python -m poetry run python -m flake8 .
```

`pyproject.toml` описывает проект и зависимости, `poetry.lock` фиксирует разрешённые версии. Оба файла добавляются в Git. Файла requirements.txt нет. При добавлении новых зависимостей lock-файл обновляется командой `python -m poetry lock`.

Хук подключается из папки репозитория:

```bash
git config core.hooksPath hooks
chmod +x hooks/pre-commit
```

В Windows команды выполняются в Git Bash. Если в папке есть `pyproject.toml`, хук запускает flake8 через Poetry; перед коммитом выполните `poetry install`. До добавления pyproject хук использует системный flake8. Конфигурация `.flake8` исключает окружения и служебные папки.

## Выполненные задания

### Средн.1 — задание 1: установить Poetry и создать проект

Создан Poetry-проект `laboratory-work-8` с пакетом `lab8_project`. Метаданные, совместимая версия Python и сборочная система находятся в `pyproject.toml`. `poetry.lock` содержит зафиксированные зависимости.

Для создания аналогичного каркаса с нуля можно выполнить `python -m poetry new --flat --name lab8_project laboratory-work-8`. В подготовленной работе каркас уже есть: повторно запускать `poetry new` внутри него не нужно.

```bash
python -m poetry install
python -m poetry check
python -m poetry show
```

На первом этапе пакет находится в корневой папке `lab8_project`. Перенос в `src` выполняется отдельным заданием. Poetry устанавливает проект в собственное окружение; вручную активировать его не требуется.

### Средн.2 — задание 3: простая функция и тест pytest

Модуль `operations.py` содержит `add_numbers(left, right)`: сложение двух целых чисел. Логические и другие типы отклоняются с `TypeError`.

В `tests/test_operations.py` находятся параметризованные проверки положительных, отрицательных чисел, нуля и неверных типов. Вычисления не печатают результат: их можно повторно использовать в других интерфейсах.

```bash
python -m poetry run python -m pytest tests/test_operations.py -v
```

Тестирование здесь обязательно по варианту. TDD не заявляется: отдельное задание № 4 «TDD для калькулятора» в вариант 1 не входит.

### Средн.3 — задание 5: структура проекта с папкой src

Пакет перенесён из корня в `src/lab8_project`. В `pyproject.toml` указано `packages = [{ include = "lab8_project", from = "src" }]`. Импорты в тестах не меняются: пакет устанавливается Poetry, а не подключается через ручное изменение `sys.path`.

После изменения расположения пакета повторите установку:

```bash
python -m poetry install
python -m poetry run python -m pytest -v
```

Папка `tests` остаётся отдельно от исходного кода. `poetry.lock` не меняет смысл при одном переносе файлов: набор зависимостей остаётся прежним.

### Повыш.1 — задание 1: мини-микросервис FastAPI

Файл `src/lab8_project/service.py`. Это отдельный запускаемый HTTP-сервис сложения без базы данных и изменяемого состояния. Он использует общую функцию из `operations.py`.

- `GET /health` возвращает `{"status": "ok"}`.
- `POST /sum` принимает JSON с целыми `left` и `right` и возвращает `{"result": ...}`.
- Pydantic описывает запрос и ответ. Строки, дробные числа, bool, лишние или отсутствующие поля отклоняются кодом 422.

```bash
python -m poetry run uvicorn lab8_project.service:app --host 127.0.0.1 --port 8000
```

Откройте http://127.0.0.1:8000/docs для интерактивного описания API или http://127.0.0.1:8000/health для проверки состояния. Для остановки сервера нажмите `Ctrl+C`.

Пример запроса в Git Bash:

```bash
curl -X POST http://127.0.0.1:8000/sum -H "Content-Type: application/json" -d '{"left": 7, "right": 5}'
```

Ожидается `{"result":12}`. `/docs` — веб-интерфейс Swagger UI: его стандартные JS/CSS загружаются из CDN и требуют интернета. Сами HTTP-маршруты и запросы curl работают локально без этого интерфейса.

`tests/test_service.py` проверяет маршруты через `TestClient`, без сетевого сервера. HTTPX установлен как зависимость группы разработки. Импорт модуля создаёт объект приложения, но не запускает сервер. Сервис рассчитан на локальное обучение, без публичного развёртывания и авторизации.

### Повыш.2 — задание 4: CLI-утилита через Poetry

Файл `src/lab8_project/cli.py`. `argparse` разбирает команду `add` и два целочисленных аргумента. В `[project.scripts]` файла `pyproject.toml` зарегистрирована точка входа `lab8 = "lab8_project.cli:main"`.

После добавления точки входа повторите установку, чтобы Poetry создал консольную команду:

```bash
python -m poetry install
python -m poetry run lab8 add 7 5
python -m poetry run lab8 add -2 3
python -m poetry run lab8 --help
python -m poetry run lab8 --version
```

Первые две команды вычисления выводят `12` и `1`. Версия утилиты — `0.1.0`. Неполные аргументы и нецелые числа вызывают сообщение argparse и код завершения 2; успешное вычисление завершается кодом 0.

Тесты CLI находятся в `tests/test_cli.py`. Утилита работает независимо от запуска HTTP-сервера, но использует ту же функцию сложения.

## Общая проверка и сборка

```bash
python -m poetry check
python -m poetry run python -m pytest -v
python -m poetry run python -m flake8 .
python -m poetry build
```

Poetry создаёт wheel и исходный архив в `dist`; эти сборочные файлы исключены из Git. Публикация в PyPI не требуется и не выполняется.

## Структура проекта на этом этапе

```text
pyproject.toml
poetry.lock
README.md
.gitignore
.flake8
hooks/pre-commit
src/lab8_project/__init__.py
src/lab8_project/operations.py
tests/test_operations.py
src/lab8_project/service.py
tests/test_service.py
src/lab8_project/cli.py
tests/test_cli.py
```
