class Emplyee:
    a = 1

    @classmethod
    def show(cls):
        print(f"The class attributes of a is {cls.a}")

    @property
    def name(self):
        return self.ename
    
    @name.setter
    def name(self, value):
        self.ename = value

e = Emplyee()
e.a = 45

e.name = "Abhinash"
print(e.name)

e.show()