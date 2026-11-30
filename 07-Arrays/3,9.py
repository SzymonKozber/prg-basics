


def compare(array1, array2):
    if array1 == array2:
        return True
    else:
        return False

arr1 = ["water", "book", "sky"]
arr2 = ["water", "book", "sky"]

if compare(arr1, arr2) == True:
    comparison = "arrays are the same"
else:
    comparison = "arrays are different"

print("Array1:", *arr1)
print("Array2:", *arr2)
print("Comparison:", comparison)