from pydantic import BaseModel, EmailStr,Field
class Product(BaseModel):
    title: str = Field(min_length= 3,max_length =50)
    price:float = Field(gt = 0 , lt = 100,description ="Must be greater than zero")
    contact_email : EmailStr
    
    
item = Product(title="Laptop",price = 939.6, contact_email="tanmay@example.com")

print(item)