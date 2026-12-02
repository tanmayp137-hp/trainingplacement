import math 

class animal :
    def get_name() :
        pass
    
    def no_of_legs() :
        pass
    
class dog(animal) :
    def __init__(self ,name ,legs):
        self.name = name
        self.legs = legs    
            
    def get_name(self):
        return self.name
    
    def no_of_legs(self):
        return self.legs
    
    
a1 = dog("Dog", 4)
print("Name of animal is :" , a1.get_name())
print("No of legs :", a1.no_of_legs())