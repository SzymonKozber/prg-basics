

file_name = input("Enter the file name: ")

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()

    lines = content.splitlines()
    words = content.split()

    print(f'File name: {file_name}')
    print(f'Number of lines: {len(lines)}')
    print(f'Number of characters: {len(content)}')
    print(f'Number of words: {len(words)}')

except FileNotFoundError:
    print("Sorry, wrong file name.")