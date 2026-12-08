import json 
with open('computer.json' , 'r') as file:
    data = json.load(file)

for key, value in data.items():
    print(key, ':', value)