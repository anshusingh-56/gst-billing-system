from models.person import Person

class Customer(Person):
    def __init__(self,name,phone,state,email='',gstin=''):
        super().__init__(name,phone)
        self.state = state
        self.email = email
        self.gstin = gstin

    def __str__(self):
        return f"{self.name} | {self.phone} | {self.state}"