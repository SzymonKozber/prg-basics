import csv


def f(value):
  with open("data.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    header = next(reader)
    salary_index = header.index("salary")

    count = 0
    for row in reader:
      if float(row[salary_index]) >= value:
        count += 1

  return count


if __name__ == "__main__":
  print(f(9200))
  print(f(11640))

