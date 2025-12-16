import utility 

#How do i factor in extensometer readings?
#How do i ensure results are in MPa
                
def calc_stress(tensile_data, initial_length):#Kn/mm = MPa
    eng_stress = []
    eng_stress_i = 0
    for i in range(len(load)):
        eng_stress_i = (load[i]/ initial_length)
        eng_stress.append(eng_stress_i)
    return eng_stress    
     