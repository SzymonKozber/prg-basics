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


def f(array):
  min_row = 0
  min_col = 0
  min_val = array[0][0]
  for i in range(len(array)):
    for j in range(len(array[i])):
      if array[i][j] < min_val:
        min_val = array[i][j]
        min_row = i
        min_col = j
  if min_row != min_col:
    return False
  return True 