class twodVector:
    def __init__(self,i,j):
        self.i=i
        self.j=j
        
    def show(self):
        print(f"The vector is {self.i}i + {self.j}j") 

class threedVector(twodVector):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k=k
        
    def show(self):
        print(f"The vector is {self.i}i + {self.j}j + {self.k}k")         

a = twodVector(1,3)
a.show()

b = threedVector(1,5,8)
b.show()
