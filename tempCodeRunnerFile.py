class calculator :
    def __init__(self, addition,subtraction, multiplication) :
        self.addition = addition
        self.subtraction = subtraction
        self.multiplication = multiplication
        
    def calculator_details(self) :
        return(f"Addition is {self.addition} ,Subtraction is {self.subtraction} , Multiplication is {self.multiplication}")
    

    
my_calculator = calculator(10,5,50)

print( "Add :" ,my_calculator.addition)

print("Sub : " ,my_calculator.subtraction)

print("mult : " ,my_calculator.multiplication)