translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}
word = input("Enter the word: ")
for key, value in translations.items():
    if key == word:
        print(value)