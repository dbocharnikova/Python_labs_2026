# импортируем функции и проводим проверку
from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import read_matrix


def check_normal_case():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("1 2\n7 -1\n", encoding="utf-8")
        assert read_matrix(path) == [[7, -1]]
    print("Обычный случай (1x2): OK")


def check_single():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("1 1\n0\n", encoding="utf-8")
        assert read_matrix(path) == [[0]]
    print("Матрица 1x1: OK")


def check_empty():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError:
            print("Пустой файл: OK")
        else:
            assert False, "Ошибка не обнаружена"


def check_zero_header():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("0 3\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError:
            print("Заголовок 0 3: OK")
        else:
            assert False, "Ошибка не обнаружена"


def check_short_row():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("1 2\n1\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as exc:
            assert "2" in str(exc), f"Ждали ссылку на строку 2, получили: {exc}"
            print("Короткая строка: OK")
        else:
            assert False, "Ошибка не обнаружена"


def check_non_integer():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("1 2\n1 x\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as exc:
            assert "2" in str(exc), f"Ждали ссылку на строку 2, получили: {exc}"
            print("Нечисловая ячейка: OK")
        else:
            assert False, "Ошибка не обнаружена"


def check_extra_rows():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("1 1\n0\n1\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError:
            print("Лишние строки данных: OK")
        else:
            assert False, "Ошибка не обнаружена"


def check_missing():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "missing.txt"
        try:
            read_matrix(path)
        except FileNotFoundError:
            print("Отсутствующий файл: OK")
        else:
            assert False, "Ошибка не обнаружена"


if __name__ == "__main__":
    check_normal_case()
    check_single()
    check_empty()
    check_zero_header()
    check_short_row()
    check_non_integer()
    check_extra_rows()
    check_missing()
    print("Все проверки пройдены")