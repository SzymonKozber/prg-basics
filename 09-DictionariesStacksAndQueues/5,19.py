import json


def number(data):
    total = 0
    for reservation in data['reservations']:
        if 'room_number' in reservation:
            total += 1
    return total


def paid(data):
    total = 0
    for reservation in data['reservations']:
        if reservation['paid'] == True:
            total += 1
    return total


def unpaid(data):
    total = 0
    for reservation in data['reservations']:
        if reservation['paid'] == False:
            total += 1
    return total


def value_of_paid(data):
    total = 0
    for reservation in data['reservations']:
        if reservation['paid'] == True:
            total += reservation['nights'] * reservation['price_per_night']
    return total


def value_of_unpaid(data):
    total = 0
    for reservation in data['reservations']:
        if reservation['paid'] == False:
            total += reservation['nights'] * reservation['price_per_night']
    return total


with open('reservations.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

print('Number of rooms:', number(data))
print('Number of paid reservations:', paid(data))
print('Number of unpaid reservations:', unpaid(data))
print('Total value of paid reservations:', value_of_paid(data))
print('Total value of unpaid reservations:', value_of_unpaid(data))