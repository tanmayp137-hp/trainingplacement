class car:
    def __init__(self , name,brand,colour ,year):
        self.name = name
        self.brand = brand
        self.colour =colour
        self.year = year 
        
    def car_details(self) :
        return(f" My car name is {self.name} of colour{self.colour} of brand {self.brand} and year {self.year}")
    
        if year < 2000 :
          print(self.name , " Should go to scrap")
          
          
car1 = car("Swift", "Maruti", "White", 2015)
car2 = car("City", "Honda", "Black", 1998)
car3 = car("Thar", "Mahindra", "Red", 2023)
car4 = car("Alto", "Maruti", "Silver", 1995)
car5 = car("Creta", "Hyundai", "Blue", 2022)

print(car1.name)
print(car1.brand)
print(car1.year)
print(car1.car_details())

print(car2.name)
print(car2.brand)
print(car2.year)
print(car2.car_details())

print(car3.name)
print(car3.brand)
print(car3.year)
print(car3.car_details())

print(car4.name)
print(car4.brand)
print(car4.year)
print(car4.car_details())


print(car5.name)
print(car5.brand)
print(car5.year)
print(car5.car_details())