def f(expression):
    n = len(expression)
    stack = []
    for char in range(n):
        if char == "(":
            stack.pop("(")
            
