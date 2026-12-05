with open('numbers.txt', 'w', encoding='utf-8') as file:
    for num in range(1, 101):
        line = (f"{num},{num**2},{num**3}")
        file.write(line + "\n")