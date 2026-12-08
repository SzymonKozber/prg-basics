import json

# 1. Odczytanie zawartości pliku json
try:
    with open("voting.json", "r", encoding="utf-8") as file:
        votes = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    votes = {}  # Jeśli plik nie istnieje lub jest pusty, zaczynamy z pustym słownikiem

# 2. Oddanie głosu na osobę
person_name = input("Name of the person you are voting for: ")

if person_name in votes:
    votes[person_name] += 1
else:
    votes[person_name] = 1

# 3. Zapisanie zaktualizowanych wyników do pliku json
with open("voting.json", "w", encoding="utf-8") as file:
    json.dump(votes, file, indent=4, ensure_ascii=False)