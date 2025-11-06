# single inheritance
class Person:
    def __init__(self,name):
        self.name = name

    def display(self):
        print(f"Name: {self.name}")

class Student(Person):
    def __init__(self,name,student_id):
        super().__init__(name)
        self.student_id = student_id

    def show(self):
        print(f"Student ID: {self.student_id}")

s = Student("Sandhyarani" , "@abc")
s.display()
s.show()
