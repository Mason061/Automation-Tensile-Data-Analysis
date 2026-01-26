import utility 
import math
import time
import numpy
 
class Tensile_test: #Class containing tensile data and sample material properties

    num_tests = 0
    initial_length = 0
    found_i_len = False
    found_shape = False
    length_units = ""
    found_len_unit = False
    sample_shape = None
    cross_sectional_width = None
    cross_sectional_length = None
    initial_cross_sectional_area = None
    eng_stress = list()
    
    '''Create setters and getters'''
    #We need the shape to calculate cross-sectional area
    #We need a way to find the cross-sectional area

    def __init__(self, material_n, columns_data): #Constructor
        self.material = material_n 
        for val in columns_data:    #Attempting to convert all numbers in dataframe to real numbers
            try:
                val = float(VAL)
            except:
                val = val
        self.tensile_data = columns_data
        self.num_tests += 1
        self.initial_length = self.find_initial_length() #Assigning initial length of sample
        self.length_units = self. find_length_units() #Assigning length units
        self.sample_shape = self.set_sample_shape() #Assigning the sample crosws-sectional area shape
        self.initial_cross_sectional_area = self.determine_cross_sectional_area() #determining initial cross-sectional area        
        self.eng_stress = self.calc_stress()
    
    def find_initial_length(self): #Function to determine the initial length of sample, if it is contained in data, or ask for initial length input 
        for key in tensile_data: #looping through tensile_data dictionary
            if key.strip().lower() == 'initial length': #finding initial length column
                for value in tensile_data[key]: 
                    if isinstance(value,(float, int)) and value is not None:#Determining if first numeric value is valid
                        self.initial_length = value #Assigning initial length 
                        self.found_i_len = True
                        break     
            #if self.found_i_len == True:        
                #return self.initial_length 
        if self.found_i_len == False:#If an initial length column was not found, or does not have ay valid values   
            while (isinstance(self.initial_length, (float, int)) == False or self.initial_length <= 0): 
                try:
                    self.initial_length = input("Input initial length (mm): ") #Ask the user to manually input the initial length of the sample
                    self.initial_length = float(self.initial_length)
                except ValueError: #Exception handling 
                    print(f"'{self.initial_length}' is an invalid input.")
        return self.initial_length

    def find_length_units(self):
        for key in tensile_data: #looping through tensile_data dictionary
            if key.strip().lower() == 'initial length': #finding initial length column
                for value in tensile_data[key]: 
                    if isinstance(value,(str, chr)) and value is not None:#Determining if first string or char value is valid
                        if value in valid_units: #Checking if the value is a valid unit of measurement
                            self.length_units = value #Assigning initial length 
                            self.found_len_unit = True
                            break     
        if self.found_i_len == False:#If an initial length column was not found, or does not have ay valid values      
            self.length_units = get_units()
        return self.length_units
    
    def set_sample_shape(self):
        shape = input("What is the shape of the sample's cross-sectional area?:\n1:Square\n2:Rectangle\n3:circle\n") #Prompting the user to select a cross-sectional area shape
        #Assigning a valid shape depending on user selection
        if shape == '1':
            self.sample_shape = "square"
        if shape == '2':
            self.sample_shape = "rectangle"
        if shape == '3':
            self.sample_shape = "circle"    
        while self.sample_shape not in valid_shapes: #Handling invalid selections
            print("invalid selection")
            try:
                shape = input("What is the shape of the sample's cross-sectional area?:\n1:Square\n2:Rectangle\n3:circle\n")
                if shape == '1':
                    self.sample_shape = "square"
                if shape == '2':
                    self.sample_shape = "rectangle"
                if shape == '3':
                    self.sample_shape = "circle"
            except ValueError: #Exception handling 
                print(f"'{shape}' is an invalid selection.")
        return self.sample_shape
    
    def determine_cross_sectional_area(self):
        while (isinstance(self.cross_sectional_width, (float, int)) == False or self.cross_sectional_width <= 0):
            try:
                self.cross_sectional_width = float(input("What is the sample cross-sectional area's width:\n"))
            except ValueError:
                print(f"'{self.cross_sectional_width}' is not a valid width")
        if self.sample_shape == "rectangle":
            while isinstance(self.cross_sectional_length, (float, int)) == False or self.cross_sectional_width <= 0:
                try:
                    self.cross_sectional_length = float(input("What is the sample cross-sectional area's length:\n"))
                except ValueError:
                    print(f"'{slef.cross_sectional_length}' is not a valid length")
        #print(f"width: {self.cross_sectional_width}\nlength: {self.cross_sectional_length}")
        if self.sample_shape == "square":
            self.initial_cross_sectional_area = self.cross_sectional_width**2
        if self.sample_shape == "rectangle":
            self.initial_cross_sectional_area = self.cross_sectional_width*self.cross_sectional_length
        if self.sample_shape == "circle":
            self.initial_cross_sectional_area = self.cross_sectional_width**2*0.5*math.pi
        return self.initial_cross_sectional_area
    
    def print_tensile_parameters(self): #Function to oputput data contained within a Tensile_test object
        print(f"Sample initial length: {self.initial_length} {self.length_units}")
        print(f"Shape of sample cross-sectional area: {self.sample_shape}")
        print(f"cross-sectional width: {self.cross_sectional_width}")
        if self.cross_sectional_length != None:
            print(f"\ncross-sectional length: {self.cross_sectional_length} {self.length_units}^2")
            
            #Deal with units and conversions
            
        print(f"sample cross-sectional area: {self.initial_cross_sectional_area} {self.length_units}^2")
        time.sleep(1.5)
    
    def print_tensile_data(self):
        i = 0
        #looping through tensile_data dict
        for key in self.tensile_data:
            i += 1
            ii = 0
            print(f"{i}: {key}")
            for value in self.tensile_data[key]:
                if value is not None:
                    ii += 1
                    print(f"{ii}: {value}")
            input()
            os.system("cls")
        time.sleep(1.5)
 





    '''***''' 
    def calc_stress(self):#Function to calculate engineering stress Kn/mm^2 = MPa
        for key in self.tensile_data:
            if key.lower().strip() == "load":
                
                print("found")
                
                for val in self.tensile_data[key]:
                    try:
                        self.eng_stress.append(val/self.initial_cross_sectional_area) #didn't i convert all data to float?
                    except ValueError:
                        print("not float")
                        
        return self.eng_stress
        
    '''Fix calc_stress, deal with units, convert to dict'''
    
    
    '''Create c++ wrapper for calculation'''
    