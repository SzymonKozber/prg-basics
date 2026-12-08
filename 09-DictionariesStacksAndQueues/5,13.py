stack = []
stack.append(2)
stack.append(3)
expression = stack.pop() + stack.pop()
print(expression)

stack = []
stack.append(2)
stack.append(4)
stack.append(1)
sum = stack.pop() + stack.pop()
expression = sum * stack.pop() 
print(expression)

stack = []
stack.append(2)
stack.append(3)
stack.append(4)
stack.append(5)
sum1 = stack.pop() + stack.pop()
sum2 = stack.pop() + stack.pop()
expression = sum1 * sum2
print(expression)

stack = []
stack.append(8)
stack.append(3)
stack.append(1)
division = (stack.pop() + stack.pop()) / stack.pop()
stack.append(division)
stack.append(3)
stack.append(2)
stack.append(4)
sum = stack.pop() - stack.pop() + stack.pop()
expression = division * sum 
print(expression)
stack = []

while True:
    token = input("Enter a number, an operator (+, -, *, /), or '=': ")

    # 3. Jeśli wpisano '=', zdejmij ostateczny wynik ze stosu i zakończ program
    if token == "=":
        result = stack.pop()
        print("Result:", result)
        break

    # 2. Jeśli wpisano operator, zdejmij dwie liczby, policz i wrzuć wynik na stos
    elif token in ("+", "-", "*", "/"):
        b = stack.pop()  # Pierwsza zdjęta to prawy argument działania
        a = stack.pop()  # Druga zdjęta to lewy argument działania

        if token == "+":
            stack.append(a + b)
        elif token == "-":
            stack.append(a - b)
        elif token == "*":
            stack.append(a * b)
        elif token == "/":
            stack.append(a / b)

    # 1. W przeciwnym razie (liczba) wrzuć ją na stos
    else:
        stack.append(float(token))