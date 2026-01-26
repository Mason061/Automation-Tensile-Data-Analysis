#import pandas 
#import numpy 
import time
import os
#import matplotlib
#import math
import get_data
import menu
import utility
#import exception_handling
import tensile_test
#import analysis
#import materials
#import plot
#import msvcrt

#control loop variables
blncontinue = True
blnmenu = True

#control loop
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
    #file_path = input("Enter the excel filepath of the test data:\n") 
    
    #loading data into data-frame 
    #data = load_excel(to_raw(file_path))#fixed later
    
    #For working
    
    data = load_txt(r"C:\Users\mason\Documents\Project\Data_materials")#Retrieving data from a .txt file
    print(data)
    
    #data = load_excel(r"C:\Users\mason\Documents\Project\Data_materials\SS316Tensiledata.xlsx")
    #data = load_excel(r"C:\Users\mason\Documents\Project\Data_materials\compression 2025-06.xls")    
    material = "SS316"
    
    #Loading column names and column data into lists
    tensile_data, column_names = load_data_to_dict(data, exclude_columns = None, include_columns = None) 

    #loading column names list and column data lists into dictionary 
    #tensile_data = col_names_col_lists_to_dict(column_names, columns_as_lists)

    #Assigning data to a Tensile_test object
    test_t = Tensile_test(material, tensile_data) 
    
    #Outputting menu and requesting selection
    while blnmenu == True:
        time.sleep(0.5)
        os.system("cls")
        menu = input("Select an option:\n1: Output sample parameters\n2: Output sample data\n3:Output engineering stress")
        if menu == '1': #process for outputting the parameters of the tensile test object
            os.system("cls")
            test_t.print_tensile_parameters()
        if menu == '2': #process for outputting the parameters of the tensile test object
            os.system("cls")
            test_t.print_tensile_data()
            
        if menu == '3': #Finish*** Access plotting menu
            os.system("cls")
            
            print(test_t.eng_stress)
            
        else:
            print("Invalid selection")
        cont = input("\nPress any button to continue\nq to quite\n")    
        #prompting the user to exit the program or repeat the loop
        if cont.strip().lower() == 'q':
            blnmenu = False    
            blncontinue = False
             
#Ending program
os.system("cls")
print("Exiting")
time.sleep(1.5)
sys.exit()


'''Edit documentation before continuing'''
'''Learn more OOP, Functional programming, file handling, and data analysis before continuing'''
'''dev fast forward to change later'''
'''Deal with different units and conversions for area. create utility/ math function convert length storing variables to dicts'''
'''Create plotting menu + better way to handle menus, menu.py'''