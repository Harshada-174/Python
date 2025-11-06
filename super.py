class Parent:
    def show(self):
        print("This is the parent class")

class Child(Parent):
    def show(self):
        # Call parent class method using super()
        super().show()
        print("This is the child class")


obj = Child()
obj.show()
