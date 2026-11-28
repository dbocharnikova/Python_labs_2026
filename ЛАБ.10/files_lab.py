# читаем матрицу из текстового файла и возвращаем список списков int.
def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    if not lines:
        raise ValueError("Файл пуст: отсутствует заголовок")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось два числа (количество строк и столбцов)")
    try:
        rows = int(header[0])
        cols = int(header[1])
    except ValueError:
        raise ValueError("Строка 1: в заголовке должны быть целые числа") from None
    if rows <= 0 or cols <= 0:
        raise ValueError("Строка 1: количество строк и столбцов должно быть больше нуля")

    data_lines = lines[1:]
    non_empty = [line for line in data_lines if line.strip() != ""]
    empty = [line for line in data_lines if line.strip() == ""]

    if empty:
        raise ValueError(f"Лишние пустые строки в данных (всего строк данных: {len(data_lines)})")
    if len(non_empty) != rows:
        raise ValueError(f"Ожидалось {rows} строк данных, получено {len(non_empty)}")

    matrix = []
    for i, line in enumerate(non_empty):
        line_number = i + 2
        parts = line.split()
        if len(parts) != cols:
            raise ValueError(f"Строка {line_number}: ожидалось {cols} чисел, получено {len(parts)}")
        row = []
        for piece in parts:
            try:
                row.append(int(piece))
            except ValueError:
                raise ValueError(f"Строка {line_number}: '{piece}' — не целое число") from None
        matrix.append(row)

    return matrix