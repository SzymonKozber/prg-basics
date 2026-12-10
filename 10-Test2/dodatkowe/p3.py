def f(array2D):
    sum1 = 0
    sum2 = 0
    n = len(array2D)
    for i in range(len(array2D)):
        for j in range(len(array2D)):
            if i == j:
                sum1 += array2D[i][j]
    for i in range(len(array2D)):
        for j in range(len(array2D)):
            if i + j == n - 1:
                sum2 += array2D[i][j]
    return sum1 == sum2

                

print(f([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(f([[2, 1], [3, 4]]))