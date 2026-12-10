def f(min_length):
  with open("data.txt", "r", encoding="utf-8") as file:
    data = file.read()

  total = 0
  for word in data.strip().split():
    clean_word = word.strip(".,!?;:\"'()-")

    has_digit = False
    for char in clean_word:
      if char in "1234567890":
        has_digit = True
        break

    if not has_digit and len(clean_word) >= min_length:
      total += 1

  return total


if __name__ == "__main__":
  print(f(8))