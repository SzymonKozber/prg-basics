def f(array):
    count = 0
    allowed = "0123456789_qwertyuioplkjhgfdsazxcvbnm"
    for username in array:
        if len(username) >= 4 and len(username) <= 12:
            is_valid = True 
            for char in username:
                if char not in allowed:
                    is_valid = False
                    break
            if is_valid:
             count += 1
    return count 

print(f(["uek","water_7_x","anna.may","a_b_c_d_e_f"]))