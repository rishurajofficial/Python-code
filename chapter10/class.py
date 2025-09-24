class Employe:
    name="harry"
    language="py"
    salary = 120000

harry = Employe()
harry.name = "Harry" #this is an instance attribute...
print(harry.name,harry.language,harry.salary) 

rohan = Employe()
rohan.name = "Rohan RAstogi" #this is an instance attribute...
print(rohan.name,harry.language,harry.salary)    