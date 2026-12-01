def number_of_words(text):
    total = 0
    words = text.split()
    for word in words:
        total += 1
    return total

def ordered(arr):
    text = arr.split()
    for i in range(len(text)):
        for j in range(len(text) - 1):
            if len(text[j]) < len(text[j + 1]):
                text[j], text[j + 1] = text[j + 1], text[j]
    return text

def alphabetically(arr):
    words = arr.split()
    for i in range(len(words)):
        for j in range(len(words) - 1):
            if words[j].lower() > words[j + 1].lower():
                words[j], words[j + 1] = words[j + 1], words[j]
    return words