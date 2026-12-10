def f(arr):
    total = 0
    for num in arr:
        if arr.count(num) == 1:
            total += num
    return total

print(f([4, 5, 7, 5, 4, 8]))
print(f([2, 2, 2, 2]))