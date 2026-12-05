import re

text = input("Enter the text: ")
vowels = re.findall(r"[aeiouy]", text, re.IGNORECASE)

print("Number of vowels:", len(vowels))