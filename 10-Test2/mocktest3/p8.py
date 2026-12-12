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
    elif item == "*":
      b = stack.pop()
      a = stack.pop()
      stack.append(a * b)
    elif item == "//":
      b = stack.pop()
      a = stack.pop()
      stack.append(a // b)
    else:
      stack.append(int(item))
  return stack.pop()


if __name__ == "__main__":
  print(f("2 3 + 4 *"))  # 20
  print(f("15 4 // 2 *"))  # 6