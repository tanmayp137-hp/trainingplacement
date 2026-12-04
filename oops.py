#create class
class person:
    #constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
        #method 
        def getAge(self):
         return self.age
#create an object
p1 = person("Atharv", 36)
#access the name
p_name = p1.name
print("name = ",p_name)
p_age = p1.get_age()
print("age = ",p_age)

