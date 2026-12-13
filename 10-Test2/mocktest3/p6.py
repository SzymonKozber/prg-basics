import json 
def f(years, course, average_grade):
    with open('data.json','r',encoding = 'utf-8') as file:
        data = json.load(file)
        count = 0 
        for student in data:
            if student['age'] >= years:
                for item in student['studies']['courses']:
                    if item['name'] == course:
                        grades = item['grades']
                        if sum(grades) / len(grades) >= average_grade:
                            count += 1
    return count 