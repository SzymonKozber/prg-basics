def f(array2D):
    n = len(array2D)
    max_count = 0 
    for i in range(n):
        for j in range(n):
            if array2D.count(array2D[i][j]) > max_count:
                max_count = array2D[i][j]
          
                    