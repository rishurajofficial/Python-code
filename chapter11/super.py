class employee:
       def __init__(self):
            print("Constructor of Employe")
       a=1
class programmer(employee):
     def __init__(self):
            print("Constructor of programmer")
     b=2
class manager(programmer):
     def __init__(self):
            super().__init__()
            print("Constructor of manager")
     c=4


#o=employee()
#print(o.a)#prints that a attribute
#print(o.b) #showa an error as there is no b attribute in Employee class
#o=programmer()
#print(o.a,o.b)

o = manager()
print(o.a,o.b,o.c)
