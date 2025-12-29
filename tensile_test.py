import utility 
 
class Tensile_test: #Class containing tensile data and sample material properties

    num_tests = 0
    initial_length = 0
    found_i_len = False
    found_shape = False
    length_units = ""
    found_len_unit = False
    sample_shape = None
    
    '''Create setters and getters'''
    #We need the shape to calculate cross-sectional area
    #We need a way to find the cross-sectional area
        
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
            while self.length_units not in valid_units:
                self.length_units = input("Input initial length units of measurement \n1: mm\n2: cm\n3: m\n4:micrometers: ").strip().lower() #Ask the user to manually input the length units of the sample
                try:
                    if self.length_units == 1:
                        self.length_units = "mm"
                    if self.length_units == 2:
                        self.length_units = "cm"
                    if self.length_units == 3:
                        self.length_units = "m"
                    if self.length_units == 4:
                        self.length_units = "micrometers"
                except ValueError: #Exception handling 
                    print(f"'{self.length_units}' is an invalid selection.")
        return self.length_units
    
    def get_sample_shape(self):
        shape = input("What is the shape of the sample's cross-sectional area?:/n1:Square/n2: Rectangle/n3: circle") #Prompting the user to select a cross-sectional area shape
        if shape == 1:
            self.sample_shape = "square"
        if shape == 2:
            self.sample_shape = "rectangle"
        if shape == 3:
            self.sample_shape = "circle"
        while self.sample_shape not in valid_shapes:
            print("invalid selection")
            try:
                shape = input("What is the shape of the sample's cross-sectional area?:/n1:Square/n2: Rectangle/n3: circle")
                if shape == 1:
                    self.sample_shape = "square"
                if shape == 2:
                    self.sample_shape = "rectangle"
                if shape == 3:
                    self.sample_shape = "circle"
            except ValueError: #Exception handling 
                print(f"'{shape}' is an invalid selection.")
        return self.sample_shape
        
    def __init__(self, material_n, columns_data): #Constructor
        self.material = material_n 
        self.tensile_data = columns_data
        self.num_tests += 1
        self.initial_length = self.find_initial_length() #Assigning initial length of sample
        self.length_units = self. find_length_units() #Assigning length units
        self.sample_shape = self.get_sample_shape() #Assigning the sample crosws-sectional area shape