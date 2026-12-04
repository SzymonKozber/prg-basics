def f(array2D):
    n = len(array2D)
    for i in range(n):
        sum1 = sum(array2D[i])
        sum2 = 0
        for j in range(n):
            sum2 += array2D[j][i]
        if sum1 != sum2:
            return False
    return True

print(f([[3,7,2],[4,2,5],[5,2,1]])) 
print(f([[3,7,2],[4,2,5],[9,2,1]]))