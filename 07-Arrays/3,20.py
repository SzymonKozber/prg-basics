arr = [7,9,2,4,5,6]
for i in range(len(arr)):
    for j in range(len(arr)-1):
        if arr[j] % 2 != 0 and arr[j+1] % 2 == 0:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print(arr)




arr = [7,9,2,4,5,6]
i = 0 
for i in range(len(arr)):
    for j in range(len(arr)-1):
        if arr[j] % 2 == 0:
            arr[j], arr[j-1] = arr[j-1], arr[j]
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
print(arr)