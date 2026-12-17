class TheoryCourse:
    def study_theory(self):
        print("Studying theory: statistics and machine learning concepts.")


class PracticalCourse:
    def do_practice(self):
        print("Doing practice: analyzing datasets with Python.")


class DataScienceCourse(TheoryCourse, PracticalCourse):
    def course_info(self):
        print("Course: Data Science")
        self.study_theory()  # inherited from TheoryCourse
        self.do_practice()   # inherited from PracticalCourse


course = DataScienceCourse()
course.course_info()

# List the methods inherited from each parent
print("\nInherited methods:")
for parent in DataScienceCourse.__bases__:
    for name, value in vars(parent).items():
        if callable(value) and not name.startswith("__"):
            print(f"- {name}() from {parent.__name__}")