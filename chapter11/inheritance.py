class employee:
    company = "ITC"
    def show(self):
        print(f"THe name of the Employe is{self.name} and the salary is {self.salary}")


class programmer(employee):
    company="itc infotech"
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")


a= employee()
b= programmer()


print(a.company, b.company)




            