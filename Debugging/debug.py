import utility
import get_data

class Tensile_test: #Class containing tensile data and sample material properties

    num_tests = 0
    initial_length = 0
    found_i_len = False
    '''Create setters and getters'''
    found_shape = False
    #We need the shape to calculate cross-sectional area
    #We need to find a way to deal with different units of measurement
        
    def find_initial_length(self): #Function to determine the initial length of sample, if it is contained in data, or ask for initial length input 
        for key in tensile_data: #looping through tensile_data dictionary
            if key.strip().lower() == 'initial length': #finding initial length column
                for value in tensile_data[key]: 
                    if isinstance(value,(float, int)) and value is not None:#Determining if first value is valid
                        self.initial_length = value #Assigning initial length 
                        self.found_i_len = True
                        break     
            if self.found_i_len == True:        
                return self.initial_length 
        if self.found_i_len == False:#If an initial length column was not found, or does not have ay valid values   
            while isinstance(self.initial_length, (float, int)) == False or self.initial_length <= 0: 
                try:
                    self.initial_length = input("Input initial length (mm): ") #Ask the user to manually input the initial length of the sample
                    self.initial_length = float(self.initial_length)
                    return self.initial_length
                except ValueError: #Exception handling 
                    print(f"'{self.initial_length}' is an invalid input.")                 
                    
    def __init__(self, material_n, columns_data): #Constructor
        self.material = material_n 
        self.tensile_data = columns_data
        self.num_tests += 1
        self.initial_length = self.find_initial_length()
    
'''Accurately identify columns and data'''

data = load_excel(r"C:\Users\mason\Documents\Project\Data_materials\SS316Tensiledata.xlsx")  
material = "SS316"
tensile_data, column_names = load_excel_to_lists(data, exclude_columns = None, include_columns = None) 
test_t = Tensile_test(material, tensile_data) 

print(test_t.initial_length)