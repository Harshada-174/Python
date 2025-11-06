# Multiple Inheritance 
class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Name: {self.name}")


class College:
    def __init__(self, college_name):
        self.college_name = college_name

    def show_college(self):
        print(f"College: {self.college_name}")


class Student(Person, College):   # inherits from both
    def __init__(self, name, college_name, student_id):
        Person.__init__(self, name)
        College.__init__(self, college_name)
        self.student_id = student_id

    def show(self):
        print(f"Student ID: {self.student_id}")



s = Student("Anuradha", "DYPCET", "S102")
s.display()
s.show_college()
s.show()
