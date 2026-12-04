import math 
class circle :
    def __init__(self , radius ):
        self.radius = radius 
        
    def calculatearea(self):
        area =math.pi * self.radius * self.radius 
        return area
    
radius = float(input("Enter radius :"))

c1 = circle(radius)

print("Area of circle :",c1.calculatearea())