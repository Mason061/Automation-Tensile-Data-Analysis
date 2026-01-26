import sys
import utility
import pandas 
#import os
#import filetype

'''Exception handling for invalid inputs'''
#Loading data from excel csv file into a pandas dataframe, data
def load_excel(file_path, delimiter = ';'): #from get_data
    try:
        file_path = file_path.strip() 
        ext = utility.get_ext(file_path) #Retrieving file extension
        if ext == '.csv':
            data = pandas.read_csv(file_path, delimiter = delimiter)
        elif ext in ['.xls','.xlsx']:
            data = pandas.read_excel(file_path)
        else:
            print("Unsupported file type")
            sys.exit()
        pandas.set_option('display.max_rows',None) #Setting display options
        pandas.set_option('display.max_columns',None)
        data = data.map(lambda x: str(x).replace(",",".") if isinstance(x, str) else x) #Formatting data frame ***I dont understand this function 
        return data
    except FileNotFoundError: #Error handling for file path not found
        print("File not found")
    except Exception as e: #Error handling for other errors that may occur
        print(f"An error occurred: {e}")
'''Raise flag on exception for user intervention before continuing'''        
        
#Collecting columns from the dataframe and creating corresponding lists\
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

#Converting column names and columns as lists to a dict 
def col_names_col_lists_to_dict(column_names, columns_as_lists):
    tensile_data = dict(zip(column_names, columns_as_lists))
    return tensile_data

'''***'''
#Retrieving data from a .txt file    
def load_txt(file_path):
    try:
        f = open(file_path, "r")
    except Exception as e:
        print(f"an error occurred: {e}")
        return
    data = f.read()
    f.close()
    return data
'''***'''
'''Polish load_txt, ensure that it outputs the same results as load_excel, format cells and columns'''    