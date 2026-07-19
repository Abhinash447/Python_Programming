class Emplyee:
    language = "Py"  # This is a class attribure
    salary = 1200000

    def get_info(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good Morning")

Abhinash = Emplyee()
Abhinash.language = "JavaScript" # This is an instance attributes

# print(Abhinash.salary, Abhinash.language)
# Abhinash.get_info()
Abhinash.greet()