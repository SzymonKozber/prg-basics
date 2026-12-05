import csv

with open('clothing.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader)  
    for row in reader:
        if float(row[5]) < 60 and int(row[6]) < 40:
            print(row[1])