def f(array):
    max_value = 0
    max_row = 0
    max_col = 0
    for i in range(len(array)):
        for j in range(len(array[i])):
            if array[i][j] > max_value:
                max_value = array[i][j]
                max_row = i
                max_col = j
    sum_row = sum(array[max_row])
    sum_col = 0
    for row in array:
        sum_col += row[max_col]
    if sum_row > sum_col:
        return True
    return False 

print(f([[1, 2, 10], [4, 5, 6]]))