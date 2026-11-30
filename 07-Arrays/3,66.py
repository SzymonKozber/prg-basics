arr = [15,8,31,47,2,19]
print(arr)
total = 0 
i = 0 
while i <len(arr):
    total += arr[i]
    i += 1
arithmetic_mean = total // len(arr)
print(arithmetic_mean)