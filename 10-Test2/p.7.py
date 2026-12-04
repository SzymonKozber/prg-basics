def f(array):
    total = 0
    for username in array:
        if 4 <= len(username) <= 12:
            is_valid = True
            for char in username:
                if not (char.islower() or char.isdigit() or char == "_"):
                    is_valid = False
                    break
            if is_valid:
                total += 1
    return total