class Programmer:
    company = "Microsoft"
    def __init__(self,name,salary,pin):
        self.name=name
        self.salary = salary
        self.pin = pin

p= Programmer("harry",120000,842002)
print(p.name,p.salary,p.pin,p.company)

r= Programmer("rohan",120000,842001)
print(r.name,r.salary,r.pin,r.company)