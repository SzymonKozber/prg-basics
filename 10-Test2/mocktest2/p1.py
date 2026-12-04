def f(player1,player2):
    total1 = 0
    for card in player1:
        if card in "AKQJT":
            total1 += 10
        else:
            total1 += int(card)
    total2 = 0
    for card in player2:
            if card in "AKQJT":
                total2 += 10
            else:
                total2 += int(card)
    return total1 >= total2

print(f("9532","K8"))
                
