def f(subjects):
    highest_avg = 0
    best = ""
    for key, value in subjects.items():
        if len(value) >= 3:
            avg = sum(value) / len(value)
            if avg > highest_avg:
                highest_avg = avg
                best = key
    return best
print(f({"math": [5, 5], "it": [4, 5, 4], "law": [3, 4, 4, 4]}))