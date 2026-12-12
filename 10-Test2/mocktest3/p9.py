import csv
def f(min_salary, max_salary):
    total = 0
    with open('data.csv','r', encoding = 'utf-8') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if int(row[9]) >= min_salary and int(row[9]) <= max_salary:
                total += 1
    return total 

print(f(5000, 7500))