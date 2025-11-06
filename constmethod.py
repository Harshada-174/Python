# Constructor and Method Using Super() keyword
class Parent:
    def __init__(self):
        print("Parent constructor called")
    
    def show(self):
        print("This is parrent method")

class Child(Parent):
    def __init__(self):
        super().__init__()      # call parent constructor
        print("Child constructor called")

    def show(self):
        super().show()
        print("This is the child method")   # call parent method

obj = Child()
obj.show()   