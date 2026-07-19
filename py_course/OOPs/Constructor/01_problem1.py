class programmer:
    company = "microsoft"

    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

    
p = programmer("Abhinash", 4500000, 8474)

print(p.name, p.company, p.salary, p.pin)