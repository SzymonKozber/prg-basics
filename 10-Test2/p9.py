import csv
def f(value):
    with open('data.csv', 'r', encoding = 'utf-8') as file:
        reader = csv.reader(file)
        count = 0
        for row in reader:
            if int(row[2]) >= value:
                count += 1
    return count
