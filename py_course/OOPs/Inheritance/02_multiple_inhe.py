class Emplyee:
    company = "ITC"
    name = "Abhiansh"
    salary = 124535
    def show(self):
        print(f"The name of Emplyee is {self.name} and the salary is {self.salary}")

class Coder:
    language = "Python"
    def printLanguage(self):
        print(f"Outof all the languages here is your language: {self.language}")

class Programmer(Emplyee, Coder):
    company = "MNC"
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")

a = Emplyee()
b = Programmer()
# print(a.company, b.company)
b.show()
b.showLanguage()
b.printLanguage()
a.show()
