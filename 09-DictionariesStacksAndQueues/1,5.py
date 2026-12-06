countries = [
{"name":"Poland", "population":38000000},
{'name': "Usa", "population":350000000},
{'name': 'Germany', "population": 82000000},
{'name': 'France', 'population': 67000000},
{'name': 'Cech Republic', 'population': 12000000}
]

for country in countries:
    print(f"{country['name']}, {country['population']}")