import queue

number = int(input('Enter the number: '))
stack = queue.LifoQueue()

# Kopia liczby do dzielenia, aby nie stracić oryginalnej wartości do wyświetlenia
n = number

# Obsługa przypadku, gdy użytkownik wpisze 0
if n == 0:
    stack.put(0)

# 1. Pętla dzieląca i wrzucająca reszty na stos
while n > 0:
    remainder = n % 2
    stack.put(remainder)
    n = n // 2

# 2. Pętla zdejmująca reszty ze stosu i budująca wynik (bez wcięcia!)
binary_number = ''
while not stack.empty():
    binary_number += str(stack.get())

print(f'Natural number: {number}')
print(f'Binary number: {binary_number}')