#debugging load_excel
import random
import pandas

def find_last_char(char_find, string): #from utility
    i = 0
    for char in string:
        #print(f"{char}, {i}")
        if char == char_find:
            pos = i
        i += 1
    return pos

def get_ext(file_path): #from utility
    
    pos = find_last_char('.', file_path)
    ext = file_path[pos:]
    return ext

'''get ext, debug -> get_data, tensile_test'''

#Loading data from excel csv file into a pandas dataframe, data
def load_excel(file_path, delimiter = ';'): #from get_data
    try:
        file_path = file_path.strip()   #Try to retrieve ext up to '.', research
        ext = get_ext(file_path)
       #print(ext) #debugging file reading issues 
        if ext == '.csv':
            data = pandas.read_csv(file_path, delimiter = delimiter)
        elif ext in ['.xls','.xlsx']:
            data = pandas.read_excel(file_path)
        else:
            print("Unsupported file type")
            sys.exit()
        pandas.set_option('display.max_rows',None)
        pandas.set_option('display.max_columns',None)
        data = data.map(lambda x: str(x).replace(",",".") if isinstance(x, str) else x)
        return data
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print(f"An error occurred: {e}")
    '''files = os.listdir('.')
    print(files)'''
'''Add functionality for .txt files'''

file1 = r"C:\Users\mason\Documents\Project\Data_materials\compression 2025-06.xls"
file2 = r"C:\Users\mason\Documents\Project\Data_materials\SS316Tensiledata.xlsx"
file3 = r"C:\Users\mason\Documents\Project\Data_materials\SS316Tensiledata.csv"
file4 = r"C:\Users\mason\Documents\Project\Data_materials\DAQ- Load  - (Timed) en 9.txt"

random.seed(a = None, version = 2)
choice = random.randint(1,4)
match choice:  
    case 1:
        file_path = file1
    case 2:
        file_path = file2
    case 3:
        file_path = file2
    case 4:
        file_path = file2
print(file_path)

#ext = get_ext("numm.nommy.nah")
#print(ext)
load_excel(f"{file_path}")
input()
'''get ext, debug -> get_data, tensile_test'''