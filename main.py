#import pandas 
#import numpy 
import time
import os
#import matplotlib
#import math
import get_data
import mech
import utility
#import exception_handling
import tensile_test
#import analysis
#import materials
#import plot
#import msvcrt

#control loop
blncontinue = True
while blncontinue == True:
    
    #menu display
    os.system("cls")
    '''print(f"q to quite")
    cont =  msvcrt.getch()
    if cont.lower() == 'q':
        os.system("cls")
        print("Are you sure you want to exit? Y - yes N - no")
        cont =  msvcrt.getch()
        if cont.lower() == 'q':
            blncontinue = False'''
            
    #Requesting user input the file-path and material  
    #material = input("Which material is being tested?")#Retrieving data fixed later
    #file_path = input("Enter the excel filepath of the test data.") 
    
    #loading data into data-frame 
    #data = load_excel(to_raw(file_path))#fixed later
    data = load_excel(r"C:\Users\mason\Documents\Project\Data_materials\SS316Tensiledata.xlsx")
    #data = load_excel(r"C:\Users\mason\Documents\Project\Data_materials\compression 2025-06.xls")    
    material = "SS316"
    #Loading column names and column data into lists
    tensile_data, column_names = load_excel_to_lists(data, exclude_columns = None, include_columns = None) 

    #loading column names list and column data lists into dictionary 
    #tensile_data = col_names_col_lists_to_dict(column_names, columns_as_lists)

    #Assigning data to a Tensile_test object
    test_t = Tensile_test(material, tensile_data) 
    
    #print(test_t.initial_length)
    #print(test_t.length_units)
    
    #prompting the user to exit the program or repeat the loop
    cont = input("\nq to quite\n")
    if cont.lower() == 'q':
            blncontinue = False
             
#Ending program
os.system("cls")
print("Exiting")
time.sleep(1.5)
sys.exit()
