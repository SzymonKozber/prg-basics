paragraph = "cat dog mouse cat rat cat mouse"
count = {}
words = paragraph.split()
for word in words:
    if word in count:
        count[word] += 1
    else: 
        count[word] = 1
print(count)
