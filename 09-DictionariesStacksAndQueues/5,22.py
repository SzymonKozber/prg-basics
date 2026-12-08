import json 
product = {}

# read product data from keyboard
product['name'] = input("Enter product name: ")
product['price'] = round(float(input("Enter product price: ")), 2)
paid_input = input("Is the product paid? (yes/no): ").strip().lower()
product['paid'] = (paid_input == 'yes')

# save product data to json file
with open('product.json', 'w', encoding='utf-8') as file:
    json.dump(product, file, indent=4)