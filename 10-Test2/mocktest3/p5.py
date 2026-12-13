def f(first_letter, last_letter):
    with open('data.txt','r',encoding = 'utf-8') as file:
        content = file.read()
        words = content.split()
        count = 0 
        for word in words:
            clean_word = word.strip(',./?!-[]()"')
            if clean_word[0] == first_letter and clean_word[-1] == last_letter:
                count += 1
    return count 