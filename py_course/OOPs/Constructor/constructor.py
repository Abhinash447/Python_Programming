class Emplyee():
    language = "C++"
    salary = 45000000

    def __init__(self, name, salary, language):
        self.name = name
        self.salary = salary
        self.language = language

        print("I am creating an object")

    def get_info(self):  # duner method which is automitacally called

        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good Morning")

# Abhinash = Emplyee()
# Abhinash.get_info()
Abhinash = Emplyee("Abhiansh", 1235550, "C++")
print(Abhinash.name, Abhinash.salary, Abhinash.language)

