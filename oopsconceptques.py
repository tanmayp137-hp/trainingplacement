import math

class shape : #parent class
    def calc_area() :
        pass
    def calc_peri() :
        pass 
    
class Circle(shape) : #child class
    
    def __init__(self , r):
        self.r= r
        
    def cal_area(self):
        return math.pi * self.r * self.r 
    
    def calc_peri(self):
        return 2 *math.pi * r
    
    
r =4
c1 = Circle(r)
print("Area of circle is ",c1.cal_area())
print("Perimeter of circle is ",c1.calc_peri())
print("Radius" ,c1.r)