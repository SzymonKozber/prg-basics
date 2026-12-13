
def f(array):
    count = 0 
    allowed = "1234567890qwertyuiopasdfghjklzxcvbnm_"
    for username in array:
        if 4<=len(username)<=12:
            for char in username:
                if char not in allowed:
                    break
                else:
                    count += 1
    return count 
