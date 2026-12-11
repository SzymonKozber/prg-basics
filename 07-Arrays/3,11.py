def bubblesort(array):
    for i in range(len(array)):
        for j in range(len(array) -1):
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
    return array

print(bubblesort([5,2,1,8,4]))
print(bubblesort([4,7,5,9,1]))
print(bubblesort([4,1,7,2,0,6]))




