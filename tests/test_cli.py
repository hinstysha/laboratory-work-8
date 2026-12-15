"""Проверки аргументов и вывода CLI-утилиты."""

import pytest

from lab8_project.cli import main


@pytest.mark.parametrize(
    "arguments, expected",
    [(["add", "7", "5"], "12\n"),
     (["add", "-2", "3"], "1\n"),
     (["add", "0", "0"], "0\n")],
)
def test_cli_add(arguments: list[str], expected: str, capsys) -> None:
    """CLI печатает сумму и сообщает об успешном завершении."""
    assert main(arguments) == 0
    assert capsys.readouterr().out == expected


@pytest.mark.parametrize("arguments", [[], ["add", "abc", "2"]])
def test_cli_invalid_arguments(arguments: list[str]) -> None:
    """Неполный или нечисловой ввод завершается кодом 2."""
    with pytest.raises(SystemExit) as error:
        main(arguments)
    assert error.value.code == 2


def test_cli_version(capsys) -> None:
    """CLI показывает версию установленного пакета и завершает работу."""
    with pytest.raises(SystemExit) as error:
        main(["--version"])
    assert error.value.code == 0
    assert capsys.readouterr().out == "lab8 0.1.0\n"
