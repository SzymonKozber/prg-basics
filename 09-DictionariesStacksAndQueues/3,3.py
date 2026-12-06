import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"  # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct


def brackets_ok(expression):
    stack = queue.LifoQueue()
    # Słownik mapujący nawias zamykający na odpowiadający mu nawias otwierający
    matching_brackets = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in expression:
        # 1. Jeśli znak jest nawiasem otwierającym -> wrzucamy na stos
        if char in "([{":
            stack.put(char)

        # 2. Jeśli znak jest nawiasem zamykającym -> sprawdzamy stos
        elif char in ")]}":
            # Jeśli stos jest pusty, nie ma czego zamknąć -> błąd
            if stack.empty():
                return False

            # Zdejmujemy ostatni otwarty nawias ze stosu
            last_open = stack.get()

            # Jeśli zdjęty nawias nie pasuje do obecnego zamykającego -> błąd
            if last_open != matching_brackets[char]:
                return False

    # 3. Na koniec stos musi być pusty (wszystkie otwarte nawiasy zostały zamknięte)
    return stack.empty()


# Sprawdzanie poszczególnych wyrażeń
for i, expr in enumerate([expression1, expression2, expression3], start=1):
    if brackets_ok(expr):
        print(f"Expression {i}: brackets OK")
    else:
        print(f"Expression {i}: brackets NOT correct")