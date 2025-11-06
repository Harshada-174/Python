class Student:
    def __init__(self):
        # Default constructor 
        self.name = "Sandhyarani"
        self.age = 20
        print("Default constructor called")

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")


# Object created with default constructor 
s1 = Student()
s1.display()

