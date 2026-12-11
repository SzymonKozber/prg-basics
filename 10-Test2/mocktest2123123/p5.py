import re
def f(first_letter, last_letter):
    with open('data.txt','r', encoding = 'utf-8') as file:
        content = file.read()
    count = 0
    for word in re.findall(r"[a-zA-z]+", content):
        if word[0] == first_letter and word[-1] == last_letter:
            count += 1
    return count 

