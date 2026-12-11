def f(arr):
    for i in range(len(arr)):
            if arr.count(arr[i]) == 1:
                return i
print(f([7, 7, 7, 2, 7]))
print(f([9, 4, 4, 4]))
            
        