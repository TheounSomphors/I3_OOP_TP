class Employee:
    def __init__(self, name, position, salary):
        # Private attributes
        self.__name = name
        self.__position = position
        self.__salary = 0
        self.set_salary(salary)  # validate the starting salary too

    # Getters
    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    # Setter with validation
    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = salary

    def display_info(self):
        print(f"Name:     {self.__name}")
        print(f"Position: {self.__position}")
        print(f"Salary:   ${self.__salary:,.2f}")
        print("-" * 30)

    def __str__(self):
        return f"{self.__name} ({self.__position}) - ${self.__salary:,.2f}"


# Create three employees
employees = [
    Employee("Sokha", "Software Developer", 1200),
    Employee("Dara", "Accountant", 900),
    Employee("Maly", "Project Manager", 1500),
]

for employee in employees:
    employee.display_info()

# Valid salary update
employees[0].set_salary(1350)
print("After raise:", employees[0])

# Invalid salary update
try:
    employees[1].set_salary(-500)
except ValueError as error:
    print("Error:", error)

print("Unchanged:", employees[1])