class Dog :
    def  __init__(self ,name ,breed):
       self.name = name
       self.breed=breed
       
    def dog_details(self) :
        return(f"My dog name is {self.name} and breed is {self.breed}") 
    
# creating an object

dog1 = Dog("Tommy" ,"Labrador ")
dog2 = Dog("Bruno", "German Shepherd")
dog3 = Dog("Rocky", "Pug")
dog4 = Dog("Max", "Bulldog")
dog5 = Dog("Buddy", "Golden Retriever")


# Access attributes and methods
print(dog1.name)
print(dog1.breed)
print(dog1.dog_details())

print(dog2.name)
print(dog2.breed)
print(dog2.dog_details())

print(dog3.name)
print(dog3.breed)
print(dog3.dog_details())

print(dog4.name)
print(dog4.breed)
print(dog4.dog_details())

print(dog5.name)
print(dog5.breed)
print(dog5.dog_details())

    
    
   
 