def f(player1,player2):
    cards = {
        "A": 10,
        "K": 10,
        "Q":10,
        "J":10,
        "T":10
    }
    total1 = 0
    total2 = 0
    for char in player1:
            if char in cards:
                total1 += cards[char]
            if char not in cards:
                total1 += int(char)
    for char in player2:
            if char in cards:
                total2 += cards[char]
            if char not in cards:
                    total2 += int(char)
    if total1 > total2:
        return True
    else:
        return False
    
print(f("AJ972","AQT72")) 
print(f("9532","K8"))