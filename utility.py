def is_float(val):
    try:
        value = float(val)
        return True 
    except ValueError:
        print(f"Invalid length, {initial_length} is not a number") 
        return False 
        
def find_last_char(char_find, string): #finds the position of the last matching character in a string 
    i = 0
    for char in string:
        #print(f"{char}, {i}")
        if char == char_find:
            pos = i
        i += 1
    return pos

'''***'''    
def find_word(word, string): #Finds the first matching character in a string
    i = 0
    for char in string:
        print(char)
'''***'''

def get_ext(file_path): #retrieves the extension of a file path
    pos = find_last_char('.', file_path)
    if file_path[-1] in ['"',"'"]: #Checking if last character is a quotation mark
        file_path = file_path[:-1] #Removing last character quotation mark
    ext = file_path[pos:] #Retriving file path after '.'
    return ext
    
def to_raw(string): #converts a string to raw format. ***Doesn't work
    return fr"{string}"

def get_units(): #Requests user input for units of measurment (length)
    units = None
    while units not in valid_units: #Continually reprompts until a valid selection is made
                units = input("Input initial length units of measurement \n1: mm\n2: cm\n3: m\n4:micrometers:\n").strip().lower() #Ask the user to manually input the length units of the sample
                try:
                    if units == '1':
                        units = "mm"
                    if units == '2':
                        units = "cm"
                    if units == '3':
                        units = "m"
                    if units == '4':
                        units = "micrometers"
                except ValueError: #Exception handling invalid selections
                    print(f"'{units}' is an invalid selection.")
    return units

    
valid_units = ["mm", "cm", "m", "micrometers"] #add more units of measurement

valid_shapes = ["square", "rectangle", "circle"] 
'''add more shapes and a method for unique shapes'''

#alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']    