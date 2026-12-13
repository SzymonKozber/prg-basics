def f(expression):
    stack = []
    for item in expression.split():
        if item == "+":
            b = stack.pop()
            a = stack.pop()
            stack.append(a+b)
        elif item == "-":
            b = stack.pop()
            a = stack.pop()
            stack.append(a-b)
        else:
            stack.append(int(item))
    return stack[0]
