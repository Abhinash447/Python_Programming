class Emplyee:
    company = "Meta"
    def showCompany(self):
        print(f"The comany name of emplyee is {self.company}")

class Programmer(Emplyee):
    salary = 4562897
    def showSalary(self):
        print(f"The programmer salary is {self.salary}")

class Manager(Programmer):
    post = "Testing Engineer"
    def level(self):
        print(f"The manager post for this role is {self.post}")

a = Manager()
a.level()