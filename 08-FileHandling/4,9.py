import csv

job_title = "Graphic Designer"
print("GRAPHIC DESIGNERS")
print("====================")
with open('it_company.csv', 'r', encoding = 'utf-8') as file:
    reader = csv.reader(file)
    for row in reader:
        if row[2] == job_title:
            first_name = row[1]
            last_name = row [0]
            email = row[3] 
            print(f'{first_name}, {last_name}, {email}')
