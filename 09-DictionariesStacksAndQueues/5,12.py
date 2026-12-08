

def f(string):
    stack = []
    for char in string:
         stack.append(char)
    reverse_stack = ""
    while stack:
         reverse_stack += stack.pop()
    return reverse_stack

user_text = input('Enter the text: ')
print(f(user_text))