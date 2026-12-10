def f(word1,word2):
    total1 = 0
    total2 = 0
    for char in word1:
        if char in "aeiouy":
            total1 += 2
        else:
            total1 += 1
    for char in word2:
        if char in "aeiouy":
            total2 += 2
        else: 
            total2 += 1
    return total1 > total2

