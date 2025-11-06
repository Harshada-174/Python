# Hybrid Inheritance 
class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Name: {self.name}")


class Student(Person):       # Inherits from Person
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id

    def show(self):
        print(f"Student ID: {self.student_id}")


class School:
    def __init__(self, school_name):
        self.school_name = school_name

    def show_school(self):
        print(f"School: {self.school_name}")


class CollegeStudent(Student, School):     # Hybrid (Student + School)
    def __init__(self, name, student_id, school_name, course):
        Student.__init__(self, name, student_id)
        School.__init__(self, school_name)
        self.course = course

    def show_course(self):
        print(f"Course: {self.course}")


# Main
s = CollegeStudent("Diksha", "S105", "DYPCET", "Computer Science Engineering")
s.display()
s.show()
s.show_school()
s.show_course()
