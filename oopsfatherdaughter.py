class Grandfather :
    def grandfather_info(self) :
       print("Inside grandfather") 
       
       
class father(Grandfather) :
    def father_info(self):
        print("Inside father")
        
class daughter(father) :
    def daughter_info(self):
        print("Father is with daughter")
        
        
sc =daughter()
sc.grandfather_info()
sc.father_info()
sc.daughter_info()