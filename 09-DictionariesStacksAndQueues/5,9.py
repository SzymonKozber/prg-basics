import csv

# Słowniki do przechowywania mapowania (litera -> województwo) oraz licznika aut
provinces = {}
car_counts = {}

# 1. Wczytanie pliku province.csv i uzupełnienie słowników
with open('province.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        letter = row['Letter']
        name = row['Name']
        provinces[letter] = name
        car_counts[name] = 0  # Każde województwo zaczyna z licznikiem 0

# 2. Odczytanie tablic rejestracyjnych z pliku vehicle.txt i zliczenie aut
with open('vehicle.txt', mode='r', encoding='utf-8') as file:
    for line in file:
        plate = line.strip()  # Usunięcie znaku nowej linii (\n)
        if plate:  # Upewnienie się, że linia nie jest pusta
            first_letter = plate[0]
            if first_letter in provinces:
                province_name = provinces[first_letter]
                car_counts[province_name] += 1

# 3. Wyświetlenie wyników
for province, count in car_counts.items():
    print(f"{province}: {count}")