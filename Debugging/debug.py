import sys
import utility
import pandas
import os

def load_data_to_dict(data, exclude_columns = None, include_columns = None):
    #print(data)
    column_names = data.columns.tolist()
    if include_columns is not None:
        column_names_mod = [col for col in column_names if col in include_columns]
    elif exclude_columns is not None:
        column_names_mod = [col for col in column_names if col not in exclude_columns]
    else:
        column_names_mod = column_names
    tensile_data = {col: data[col].tolist() for col in column_names_mod} #Converting tensile data to a dictionary
    print("File loaded successfully") 
    return tensile_data, column_names_mod

'''***'''
#Retrieving data from a .txt file    
def load_txt(file_path):
    try:
        os.chmod(file_path, 0o666) #Alter file permissions
        f = open(file_path, "r")
    except FileNotFoundError:
        print("File not found.")
        return
    except Exception as e:
        print(f"an error occurred: {e}")
        return
    data = f.read()
    f.close()
    return data


def word_seperator(flag, string): #Seperates words in a string into lists
    i = 0
    for char in string: #Looping through characters in the string 
        try:
            if string[i+1] == flag:
                print(string[:i+1])
                input()
            i += 1
        except IndexError:
            print(string[:i+1])
            input()
        except Exception as e:
            print(f"An error ocurred: {e}")

'''***'''        
data = load_txt(r"C:\Users\mason\Documents\Project\Data_materials\DAQ- Load  - (Timed) en 9.txt")#Retrieving data from a .txt file
#tensile_data, column_names = load_data_to_dict(data, exclude_columns = None, include_columns = None)
#print(data)
word_seperator(' ',data)

#~Consider shelving non-essential features to work on core functionality