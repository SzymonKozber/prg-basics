file_name = 'it_company.csv'

with open(file_name, 'r') as file:
     split_lines = file.read().splitlines()
count = 0
for line in split_lines:
    print(line)
    count += 1
    if count == 5:
     enter = input("Press Enter Key...")
     count = 0 
