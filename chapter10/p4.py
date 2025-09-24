class Caalculator:
    def __init__(self,n):
       self.n = n
    def square(self):
         print(f"the square is {self.n*self.n}")

    def cube(self):
         print(f"the cube is {self.n*self.n*self.n}")

    def squroot(self):
         print(f"the squareroot is {self.n*1/2}") 

    @staticmethod
    def hello():
        print("hello i am there")         
             
a = Caalculator(4)
a.square()
a.cube()
a.squroot()
a.hello()