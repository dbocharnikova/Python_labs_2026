# импортируем функции
from table import (row_sums, column_sums, diagonal_pattern, transform)
# запрашиваем размеры
rows=int(input("Количество строк: "))
columns=int(input("Количество столбцов: "))
# вводим саму таблицу
matrix=[]
for _ in range(rows):
    row=[int(part) for part in input("Строка таблицы: ").split()]

    while len(row)!=columns:
        print(f"Нужно ровно {columns} чисел")
        row=[int(part) for part in input("Повторите строку: ").split()]
    matrix.append(row)
# вводим исходную таблицу
print("Исходная талица:")
for row in matrix:
    print(*row)
# показываем суммы
print("Суммы строк:", row_sums(matrix))
print("Суммы столбцов:", column_sums(matrix))
# запрашиваем диагональный узор и выводим
size=int(input("Размер диагонального узора (положительное число): "))
while size<1:
    size=int(input("Нужно положительное число. Повторите: "))

print("Диагональный узор:")
for row in diagonal_pattern(size):
    print(*row)
# индивидуальный вариант 11, выводим данные
print("Исходная таблица ещё раз:")
for row in matrix:
    print(*row)

print("Таблица после преобразования: ")
for row in transform(matrix):
    print(*row)
