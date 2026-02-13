def is_in_range(number, min_value, max_value):
    if (number >= min_value and number <= max_value):
        return "True"
    return "False"
    
print(is_in_range(50,0,100))
print(is_in_range(-75,-100,-50))