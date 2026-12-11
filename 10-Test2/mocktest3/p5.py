def f(letter):
    total = 0
    signs = ".,!?;:()'"
    with open('data.txt', 'r', encoding = 'utf-8') as file:
        content = file.read()
    words = content.strip().split()
    for word in words:
        for char in word:
            if char in signs: 
                continue 
        if word.lower().count(letter.lower()) >= 2:
            total += 1
    return total 

print(f("a"))