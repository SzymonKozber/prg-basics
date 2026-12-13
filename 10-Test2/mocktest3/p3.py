def f(array2D):
    n = len(array2D)
    for i in range(n):
        sum_row = 0
        sum_col = 0
        for j in range(n):
            sum_row += array2D[i][j]
            sum_col += array2D[j][i]

    if sum_row != sum_col:
        return False
    return True 
