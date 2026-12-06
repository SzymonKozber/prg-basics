price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}
# bedore discout
for key, value in price_list.items():
    print(f'{key}, {value}')

# total value before the discount
total1 = 0
for key, value in price_list.items():
    total1 += value
    total1 = round(total1, 2)
print(total1)

# modifying prices
# modifying prices
for key, value in price_list.items():
    price_list[key] = round(value * 0.9, 2)

# printing after the discount
for key, value in price_list.items():
    print(f'{key}, {value}')

# total value after the discount
total2 = 0
for key, value in price_list.items():
    total2 += value 
    total2 = round(total2, 2)
print(total2)