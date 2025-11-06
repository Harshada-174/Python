class Parent:
    def __init__(self):
        print("Parent class constructor called")

class Child(Parent):
    def __init__(self):
        # Call parent class constructor using super()
        super().__init__()
        print("Child class constructor called")

obj = Child()
