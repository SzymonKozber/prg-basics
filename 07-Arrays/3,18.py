
import MyArrays

numbers = [7, 3, 8, 5, 2]

print("Numbers:", end=" ")
print(*numbers, sep=",")
print("Second largest number:", MyArrays.second_largest(numbers))
print("Median:", MyArrays.median(numbers))
print("Smallest and largest number:", end=" ")
print(*MyArrays.two_element(numbers), sep=",")
print("Numbers as a string:", MyArrays.string(numbers))