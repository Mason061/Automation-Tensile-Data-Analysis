#import pandas 
#import numpy 
#import time
#import os
#import matplotlib
#import math
import get_data
import mech
import utility
#import exception_handling
import tensile_test
#import analysis

#Requesting user input the file-path and material  
#material = input("Which material is being tested?")#Retrieving data fixed later
#file_path = input("Enter the excel filepath of the test data.") 

#loading data into data-frame 
#data = load_excel(to_raw(file_path))#fixed later
data = load_excel(r"C:\Users\mason\Documents\Project\Data_materials\SS316Tensiledata.xlsx")  
material = "SS316"
#Loading column names and column data into lists
columns_as_lists, column_names = load_excel_to_lists(data, exclude_columns = None, include_columns = None) #Can I skip this step

#loading column names list and column data lists into dictionary 
tensile_data = col_names_col_lists_to_dict(column_names, columns_as_lists)

#Assigning data to a Tensile_test object
test_t = Tensile_test(material, tensile_data) 

