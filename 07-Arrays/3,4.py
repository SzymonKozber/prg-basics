arr = [-15,-8,-31,47,-2,19]
max = arr[0]
min = arr[0]
for num in arr:
    if num >max:
        max = num 
    if num < min:
        min = num
print(max,min)
















arr = [-15,8,-31,47,-2,19]
min = arr[0]
max = arr[0]
for num in arr:
    if num < min:
        min = num
    if num > max:
        max = num 
print(min, max)