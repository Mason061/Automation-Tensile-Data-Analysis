def is_float(val):
    try:
        value = float(val)
        return True 
    except ValueError:
        print(f"Invalid length, {initial_length} is not a number") 
        return False 
        
def find_last_char(char_find, string): #finds the last matching character in a string 
    i = 0
    for char in string:
        #print(f"{char}, {i}")
        if char == char_find:
            pos = i
        i += 1
    return pos

def get_ext(file_path): #retrieves the extension of a file path
    pos = find_last_char('.', file_path)
    if file_path[-1] in ['"',"'"]:
        file_path = file_path[:-1]
    ext = file_path[pos:]
    return ext
    
def to_raw(string): #converts a string to raw format.
    return fr"{string}"
    
valid_units = ["mm", "cm", "m", "micrometers"] #add more units of measurement

valid_shapes = ["square, rectangle, circle"] #add more shapes and a method for unique shapes