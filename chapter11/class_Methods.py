class Employee:
    a=1
    @classmethod #we can directly use the class attribute
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e = Employee()
e.a = 45

e.show()
