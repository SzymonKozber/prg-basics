hotels_in_Krakow = [
   {"name":"Sky","price":320.00},
   {"name":"Metropol","price":480.00},
   {"name":"New Port","price":420.00},
   {"name":"Aparthotel","price":390.00}
]

hotels_in_Sopot = [
   {"name":"Focus","price":510.00},
   {"name":"Aqua","price":345.00},
   {"name":"La Boutique","price":390.00},
   {"name":"Marina","price":410.00}
]

def hotel_list(hotels):
    if hotels == 'hotels_in_Krakow':
        names = ['Sky' , 'Metropol', 'New Port', 'Aparthotel'] 
    if hotels == 'hotels_in_Sopot':
        names = ['Focus' , 'Aqua', 'La Boutiquq', 'Marina']
    return names
print(hotel_list('hotels_in_Krakow'))