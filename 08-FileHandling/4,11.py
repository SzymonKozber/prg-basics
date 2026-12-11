with open('numbers.txt', 'w', encoding='utf-8') as file:
    for num in range(1, 101):
        line = (f"{num},{num**2},{num**3}")
        file.write(line + "\n")



with open('2nd3rd power.txt', 'w') as file:
    for row in file:
        for i in range(1,101):
            print(f'{i}, {i**2}, {i**3}')