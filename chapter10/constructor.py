class Employe:
    language="py"
    salary = 120000

    def __init__(self,name,salary,language): #dunder method which is automatically called
        self.name= name
        self.salary= salary
        self.language = language

        print("I am creating an object")

    def getInfo(self):
        print(f"The language is{self.language}")
    
    @staticmethod
    def greet():
        print("good morning")    
        

harry = Employe("Harry",130000,"javaScript")
#harry.language = "javaScript" #this is an instance attribute...
print(harry.language,harry.salary)
harry.getInfo()
harry.greet()

#this can be written as Employe.hetinfo(harry)