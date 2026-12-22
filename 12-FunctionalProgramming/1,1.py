###
# Calculates arithmetic mean of two integer numbers
#
def mean(x,y):
   arithmetic_sum = (x + y) / 2
   return arithmetic_sum

# takes two numbers from keyboard
n1 = int(input("Enter the number: "))
n2 = int(input("Enter the number: "))

# calculates arightmtic mean and print result
result = mean(n1,n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')
