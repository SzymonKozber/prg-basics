###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file:
    i = 0
    for line in file:
        print(i+1, line, end="")
        i += 1