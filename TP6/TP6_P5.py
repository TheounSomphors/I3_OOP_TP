class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []

    def add_student(self, name):
        name = name.strip()
        if not name:
            print("Error: Student name cannot be empty.")
        elif self.__find_student(name) is not None:
            print(f"Error: {name} is already registered.")
        else:
            self.__students.append(name)
            print(f"{name} has been added.")

    def remove_student(self, name):
        student = self.__find_student(name.strip())
        if student is None:
            print(f"Error: {name} is not registered.")
        else:
            self.__students.remove(student)
            print(f"{student} has been removed.")

    def display_students(self):
        print(f"\n{self.__course_code} - {self.__course_name}")
        if not self.__students:
            print("No students registered.")
        for number, student in enumerate(self.__students, start=1):
            print(f"{number}. {student}")

    def student_count(self):
        return len(self.__students)

    # Private helper: search without caring about upper or lower case
    def __find_student(self, name):
        for student in self.__students:
            if student.lower() == name.lower():
                return student
        return None


course = Course("Object-Oriented Programming", "CS201")

# Test with five students
for name in ["Sokha", "Dara", "Maly", "Vanna", "Sreyneang"]:
    course.add_student(name)

course.display_students()
print("Total students:", course.student_count())

# Test duplicate registration
print()
course.add_student("Dara")
course.add_student("dara")

# Test removal
course.remove_student("Vanna")
course.remove_student("Piseth")

course.display_students()
print("Total students:", course.student_count())