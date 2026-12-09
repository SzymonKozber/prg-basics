import json


def f(years, course, average_grade):
  with open("j.json", "r", encoding="utf-8") as file:
    data = json.load(file)

  count = 0
  for student in data:
    if student["age"] >= years:
      for item in student["studies"]["courses"]:
        grades = item["grades"]
        if item["name"] == course and sum(grades) / len(grades) >= average_grade:
          count += 1

  return count


if __name__ == "__main__":
  print(f(21, "statistics", 4))