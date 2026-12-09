def f(subjects):
  best_subject = ""
  highest_avg = 0

  for subject, grades in subjects.items():
    avg = sum(grades) / len(grades)
    if avg > highest_avg:
      highest_avg = avg
      best_subject = subject

  return best_subject


if __name__ == "__main__":
  print(f({"math": [3, 4, 4], "geo": [5, 4, 4, 4], "comp": [5, 4]}))  # comp