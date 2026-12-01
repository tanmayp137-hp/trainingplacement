class company():
    def get_company_name(self):
        print("in parent class company")
        return"google"

class employee(company):
    def info(self):
        c_name = super().get_company_name()
        print("tanmay works at", c_name)
    
emp = employee()
emp.info()