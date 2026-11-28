# импортируем функции
import sys
from pathlib import Path

from files_lab import read_matrix
from table1 import row_sums, column_sums, export_csv


# повторяем ввод, пока пользователь не введёт целое > 0.
def read_positive_integer(prompt="Введите целое число больше нуля: "):
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Не целое число. Попробуйте ещё раз.")
            continue
        if value <= 0:
            print("Должно быть больше нуля. Попробуйте ещё раз.")
            continue
        return value


# индивидуальный вариант 14, считаем сумму положительных элементов с нечётным индексом столбца
def selected_sum(matrix):
    total = 0
    for row in matrix:
        for j, value in enumerate(row):
            if j % 2 == 1 and value > 0:
                total += value
    return total


# вспомогательное
def format_row(values):
    return " ".join(str(v) for v in values)


# основная программа
def main():
    folder = Path(__file__).resolve().parent
    source = folder / "matrix.txt"
    target = folder / "report.txt"
    csv_path = folder / "matrix.csv"

# прописываем чтение и проверку
    try:
        matrix = read_matrix(source)
    except FileNotFoundError:
        print(f"Файл не найден: {source}")
        return
    except UnicodeError:
        print("Ошибка кодировки: файл должен быть в UTF-8")
        return
    except OSError as exc:
        print(f"Ошибка доступа к файлу: {exc}")
        return
    except ValueError as exc:
        print(f"Ошибка формата файла: {exc}")
        return

# формируем отчёт
    report_lines = [
        f"Суммы строк: {format_row(row_sums(matrix))}",
        f"Суммы столбцов: {format_row(column_sums(matrix))}",
        f"Результат варианта: {selected_sum(matrix)}",
    ]

# записываем отчет
    try:
        with open(target, "w", encoding="utf-8") as file:
            file.write("\n".join(report_lines) + "\n")
    except OSError as exc:
        print(f"Не удалось записать отчёт: {exc}")
        return

# дополнительно(CSV)
    try:
        export_csv(matrix, csv_path)
        print(f"CSV сохранён: {csv_path.name}")
    except OSError as exc:
        print(f"Не удалось сохранить CSV: {exc}")

    print(f"Отчёт сохранён: {target.name}")
    for line in report_lines:
        print(line)


# демонстрируем ввод
def demo_read_positive_integer():
    print("Проверка read_positive_integer.")
    print("Введите: abc, потом 0, потом -2, потом 3.")
    value = read_positive_integer()
    print(f"Принято: {value}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--demo-input":
        demo_read_positive_integer()
    else:
        main()