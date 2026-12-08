import json
data = {
    'actors' :['Chris Evans', 'Robert Downey Jr', 'Mark Ruffalo', 
                'Scarlet Johanson', 'Tom Holland'],
    'date' : 2015,
    'title' : 'Age of Ultron',
    'villain' : 'Ultron',
    'time' : '213 minutes'
}

with open('favourite.json', 'w') as file:
    json.dump(data, file, indent = 4)