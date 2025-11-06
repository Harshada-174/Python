# Hierarchical Inheritance 
class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Name: {self.name}")


class SchoolStudent(Person):   # Child 1
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def show_grade(self):
        print(f"Class: {self.grade}")


class CollegeStudent(Person):   # Child 2
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def show_course(self):
        print(f"Course: {self.course}")


# Main
s1 = SchoolStudent("Adinath", "10th")
s1.display()
s1.show_grade()

s2 = CollegeStudent("Hrithik", "B.Tech")
s2.display()
s2.show_course()
