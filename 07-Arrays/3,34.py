def identity_matrix(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(1)
            else:
                row.append(0)
        matrix.append(row)
    return matrix


def print_2d(array):
    for row in array:
        for item in row:
            print(item, end=" ")
        print()  # przejście do nowej linii po każdym wierszu


# Wywołanie dla rozmiarów 3, 5 oraz 8:
for size in [3, 5, 8]:
    print_2d(identity_matrix(size))
    print()  # pusty odstęp między macierzami