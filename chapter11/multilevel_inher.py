class employee:
       a=1
class programmer(employee):
    b=2
class manager(programmer):
    c=4


o=employee()
print(o.a)#prints that a attribute
#print(o.b) #showa an error as there is no b attribute in Employee class
   
o=programmer()
print(o.a,o.b)

o = manager()
print(o.a,o.b,o.c)