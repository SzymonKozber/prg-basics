def f(array):
    min_val = array[0][0]
    min_row = 0
    min_col = 0

    # 1. Szukamy najmniejszej wartości i zapamiętujemy jej indeksy (i, j)
    for i in range(len(array)):
        for j in range(len(array[i])):
            if array[i][j] < min_val:
                min_val = array[i][j]
                min_row = i
                min_col = j

    # 2. Dopiero po przejściu całej tablicy sprawdzamy, czy indeks wiersza == indeks kolumny
    if min_row == min_col:
        return True
    return False

print(f([[7,8],[5,3],[9,4]]))       # True (minimum 3 jest na pozycji [1][1])
print(f([[7,8,5,3],[9,4,2,6]]))   # False (minimum 2 jest na pozycji [1][2])