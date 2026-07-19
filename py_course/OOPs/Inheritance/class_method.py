class Emplyee:
    a = 1

    @classmethod
    def show(cls):
        print(f"The class attribtes of a is {cls.a}")

e = Emplyee()
e.a = 45
e.show()