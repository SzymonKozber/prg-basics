def f(first_letter,last_letter):
    with open('data.txt', 'r', encoding = 'utf-8') as file:
        data = file.read()
    count = 0
    words = data.strip().split()
    for word in words:
        if word[0] == first_letter and word[-1] == last_letter:
            count += 1
    return count 
        