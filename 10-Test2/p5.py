import re


def f(first_letter, last_letter):
  with open("data.txt", "r", encoding="utf-8") as file:
    data = file.read()

  count = 0
  for word in re.findall(r"[a-zA-Z]+", data):
    if word[0] == first_letter and word[-1] == last_letter:
      count += 1

  return count

print(f("w","d"))





def f(first_letter, last_letter):
  count = 0
  with open('data.txt','r',encoding = 'utf-8') as file:
    content = file.read()
  words = content.strip().split()
  for word in words:
    clean_word = word.strip(',./?;:!()[]"\'-')
    if clean_word[0] == first_letter and clean_word[-1] == last_letter:
      count += 1
  return count 
