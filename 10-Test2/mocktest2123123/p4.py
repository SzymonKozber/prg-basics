def f(subjects):
    avarage_grade = 0

    for subject, grades in subjects.items():
        avg = sum(grades) / len(grades)
        if avg > avarage_grade:
            avarage_grade = avg
            best_subject = subjects
    return best_subject



