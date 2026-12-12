import re
def f(plates):
    total = 0
    for plate in plates:
        correct = re.findall(r"^[A-Z]{2}\d{5}$", plate)
        if correct:
            total += 1
    return total 

print(f(["KR12345", "kr12345", "KR1234", "KRA1234", "WA98765"]))