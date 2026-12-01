arr1 = [1,2,3]
arr2 = [1,2,3,4]
result = True
for i in arr1:
    if i not in arr2:
        result = False
        break 
print(result)