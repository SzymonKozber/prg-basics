def f(hand1, hand2):
    points = {
        "1": 10
    }
    total1 = 0
    total2 = 0
    for char in hand1:
        if char in points:
            total1 += 10
        if char not in points:
            total1 += int(char)
    for char in hand2:
        if char in points:
            total2 += 10
        if char not in points:
            total2 += int(char)
    return total1 >= total2

print(f("123", "654"))
print(f("234", "11"))