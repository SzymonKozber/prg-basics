file_name = 'it_company.csv'
job_title = 'Software Engineer'
counter = 1
with open(file_name, 'r') as file:
    for line in file:
        if job_title in line:
            counter += 1
            print(f'{counter}. {line}')