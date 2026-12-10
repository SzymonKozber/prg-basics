import csv


def f(gender, min_salary):
  with open("data.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)
    total = 0
    i = 0
    for line in reader:
      if line[2] == gender:
        if int(line[9]) >= min_salary:
          total += int(line[9])
          i += 1
    if i == 0:
      return 0
    result = round(total / i, 2)
  return result


if __name__ == "__main__":
  print(f("Female", 8000))