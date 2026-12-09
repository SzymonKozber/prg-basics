def f(expression):
  stack = []

  for item in expression.split():
    if item == "+":
      b = stack.pop()
      a = stack.pop()
      stack.append(a + b)
    elif item == "-":
      b = stack.pop()
      a = stack.pop()
      stack.append(a - b)
    else:
      stack.append(int(item))

  return stack[0]


if __name__ == "__main__":
  print(f("2 3 +"))  # 5
  print(f("2 6 + 4 5 - +"))  # 7
  print(f("11 7 + 15 - 14 +"))  # 11