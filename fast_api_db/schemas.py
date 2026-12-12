from pydantic import  BaseModel

class EmployeeCreate(BaseModel):
    FirstName : str
    Email : str
    Salary : float
    
class EmployeeResponse(EmployeeCreate):
    EmployeeID : int
    #model_config = ConfigDict(from_attributes = True)
    class config:
        from_attributes = True