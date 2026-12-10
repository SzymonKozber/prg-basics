def f(products):
    min_difference = 1000000000000
    for key, value in products.items():
        difference = max(value) - min(value)
        if difference < min_difference:
            min_difference = difference
            best_product = key
    return best_product

print(f({"milk": [4.5, 4.2, 4.8], "bread": [5.0, 5.5], "butter": [7.0, 9.5]}))