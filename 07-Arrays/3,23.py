import MyText
text = 'An apple a day keeps the doctor away'
print(f'Text: {text}')
print(f'Number of words: {MyText.number_of_words(text)}')
print(f'Words from the longest: {",".join(MyText.ordered(text))}')
print(f'Words ordered alphabetically: {",".join(MyText.alphabetically(text))}')