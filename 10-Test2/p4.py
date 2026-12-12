def f(subjects):
    best_subject = "" 
    highest_avg = 0
    for subject, grades in subjects.items():
        avg = sum(grades) / len(grades)
        if avg > highest_avg:
            highest_avg = avg
            best_subject = subject
    return best_subject


