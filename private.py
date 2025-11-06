# private

class Student:
    def __init__(self, grade):
        self.__grade = grade   # Private attribute

    def __display(self):       # Private method
        print("Private Attribute (Grade):", self.__grade)

    def access_private(self):
        self.__display()

s1 = Student("A")

s1.access_private()
