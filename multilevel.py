# Multilevel Inheritance 
class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Name: {self.name}")


class Student(Person):   # inherits from Person
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id

    def show(self):
        print(f"Student ID: {self.student_id}")


class CollegeStudent(Student):   # inherits from Student
    def __init__(self, name, student_id, course):
        super().__init__(name, student_id)
        self.course = course

    def show_course(self):
        print(f"Course: {self.course}")



s = CollegeStudent("Sandhyarani", "S103", "B.Tech Computer Science")
s.display()
s.show()
s.show_course()
