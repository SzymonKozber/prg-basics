import re
with open("files.txt","r") as file:
    content = file.read()
    extensions = re.findall(r"\S+\.\w{4}\b", content)
    for extension in extensions:
        print(extension)