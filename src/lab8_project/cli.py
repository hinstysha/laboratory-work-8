"""CLI-утилита лабораторной работы № 8, установленная через Poetry."""

import argparse
from importlib.metadata import version
from typing import Optional, Sequence

from lab8_project.operations import add_numbers


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Разбирает аргументы командной строки и выводит результат сложения."""
    parser = argparse.ArgumentParser(
        prog="lab8", description="Сложение двух целых чисел."
    )
    parser.add_argument(
        "--version", action="version",
        version=f"%(prog)s {version('laboratory-work-8')}",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    add_parser = commands.add_parser("add", help="сложить два целых числа")
    add_parser.add_argument("left", type=int, help="первое число")
    add_parser.add_argument("right", type=int, help="второе число")
    arguments = parser.parse_args(argv)
    print(add_numbers(arguments.left, arguments.right))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
