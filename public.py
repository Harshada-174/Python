
# public access specifier
class Student:
    def __init__(self, name):
        self.name = name   

    def display(self):
        print("Public Attribute (Name):", self.name)

s1 = Student("Sandhyarani Torase")

print("Accessing Public Attribute:", s1.name)
s1.display()
