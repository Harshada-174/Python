class Student:
    def __init__(self, name, age):
        
        # Parameterized constructor 
        self.name = name
        self.age = age
        print("Parameterized constructor called")

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")


# Objects created with parameterized constructor
s1 = Student("Hrithik", 19)
s2 = Student("Adinath", 19)

s1.display()
s2.display()
