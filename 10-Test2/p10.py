def f(array):
  min_value = array[0][0]
  min_row = 0
  min_col = 0

  for i in range(len(array)):
    for j in range(len(array[i])):
      if array[i][j] < min_value:
        min_value = array[i][j]
        min_row = i
        min_col = j

  return min_row == min_col


if __name__ == "__main__":
  print(f([[7, 8], [5, 3], [9, 4]]))  # True  (3 jest na [1][1])
  print(f([[7, 8, 5, 3], [9, 4, 2, 6]]))  # False (2 jest na [1][2])