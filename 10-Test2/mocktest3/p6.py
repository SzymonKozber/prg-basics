import json
def f(max_age, course):
    with open('data.json', 'r', encoding = 'utf-8') as file:
        data = json.load(file)
    total = 0
    for student in data:
        if student['age'] <= max_age:
            for item in student['studies']['courses']:
                if item['name'] == course:
                    if 5 in item['grades']:
                        total += 1
    return total 


print(f(22, "statistics"))



                    
