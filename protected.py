# protected 

class Student:
    def __init__(self, age):
        self._age = age   # Protected attribute

    def _display(self):
        print("Protected Attribute (Age):", self._age)

s1 = Student(20)

print("Accessing Protected Attribute:", s1._age)
s1._display()

