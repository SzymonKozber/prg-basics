def f(array2D):
    for i in range(len(array2D)):
        for j in range(len(array2D[i])):
            if array2D[i][j] != array2D[j][i]:
                return False
    return True

print(f([[1, 2, 3], [2, 5, 6], [3, 6, 9]]))
print(f([[1, 2], [3, 1]]))