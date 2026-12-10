import json


def f(course, min_grades_count):
  with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

  total = 0
  for student in data:
    for item in student["studies"]["courses"]:
      if item["name"] == course:
        grades = item["grades"]
        if len(grades) >= min_grades_count and min(grades) >= 3:
          total += 1

  return total

print(f("programming", 3))