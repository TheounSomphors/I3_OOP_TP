class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Salary: ${self.salary:,.2f}")


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display_info(self):  # overrides Employee.display_info()
        print("Role: Manager")
        super().display_info()
        print(f"Department: {self.department}")


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def display_info(self):  # overrides Employee.display_info()
        print("Role: Developer")
        super().display_info()
        print(f"Programming language: {self.programming_language}")


employees = [
    Employee("Vanna", 800),
    Manager("Maly", 1500, "Information Technology"),
    Developer("Sokha", 1200, "Python"),
]

for employee in employees:
    employee.display_info()
    print("-" * 30)