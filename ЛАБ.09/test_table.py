# импортируем функции
from table import row_sums, column_sums, diagonal_pattern, transform
# проверяем суммы строк и столбцов
assert row_sums([[1, 2, 3], [4, 5, 6]])==[6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]
# проверка одной ячейки
assert row_sums([[7]])==[7]
assert column_sums([[7]])==[7]
assert diagonal_pattern(1)==[[0]]
# проверка один столбец, три строки
assert row_sums([[1], [-1], [0]])==[1, -1, 0]
assert column_sums([[1], [-1], [0]])==[0]
# проверка пустой матрицы
assert row_sums([])==[]
assert column_sums([])==[]
assert transform([])==[]
# проверка узора 3х3
assert diagonal_pattern(3)==[[0, 1, 1], [2, 0, 1], [2, 2, 0]]
# проверка индивидуального варианта 11
assert transform([[-2, 0, 3], [4, -5, 6]])==[[-1, 0, 3], [2, -5, 3]]
# проверка независимости, при изменении результата исходная матрица не должна измениться
source=[[-2, 0, 3], [4, -5, 6]]
result=transform(source)
result[0][0]=999
assert source[0][0]==-2
# выводим итог проверки
print("Все проверки пройдены")
