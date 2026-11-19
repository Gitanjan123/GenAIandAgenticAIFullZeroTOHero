name = "Ravi"
age = 25
print(f"Hello {name}, you are {age}")

skills = ["Java", "Spring", "SQL"]
skills.append("Python")
for skill in skills:
    print(skill)

person = {"name": "Ravi", "age": 25}
print(person["name"])

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ravi"))

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def raise_salary(self, percent):
        self.salary += self.salary * percent / 100

emp = Employee("Ravi", 50000)
emp.raise_salary(10)
print(emp.salary)