# возвращаем список сумм каждой строки, для [] возвращаем [].
def row_sums(matrix):
    sums=[]
    for row in matrix:
        total=0
        for value in row:
            total+=value
        sums.append(total)
    return sums
# возвращаем список сумм каждого столбца, для [] возвращаем [].
def column_sums(matrix):
    if not matrix:
        return []

    columns=len(matrix[0])
    sums=[0]*columns

    for row in matrix:
        for column in range(columns):
            sums[column]+=row[column]
    return sums
# квадратная таблица size×size: диагональ 0, выше 1, ниже 2.
def diagonal_pattern(size):
    result=[]
    for row in range(size):
        new_row=[]
        for column in range(size):
            if row==column:
                new_row.append(0)
            elif row<column:
                new_row.append(1)
            else:
                new_row.append(2)
        result.append(new_row)
    return result
# индивидуальный вариант 11, возвращаем новую матрицу, исходную не меняем, для [] возвращаем [].
def transform(matrix):
    result=[]
    for row in matrix:
        new_row=[]
        for value in row:
            if value%2==0:
                new_row.append(value//2)
            else:
                new_row.append(value)
        result.append(new_row)
    return result
