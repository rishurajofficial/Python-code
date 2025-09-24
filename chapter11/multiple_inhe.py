class employee:
    company = "ITC"
    name="default name"
    def show(self):
        print(f"THe name of the Employe is {self.name} and the company is {self.company}")


class coder:
    language="Python"
    def printLanguage(self):
        print(f"Out of all the languages here is your language:{self.language}")


class programmer(employee,coder):
    company="itc infotech"
    def showLanguage(self):
        print(f"The name of company is {self.company} and he is good with {self.language} language")


a= employee()
b= programmer()


b.show()
b.showLanguage()
b.printLanguage()

