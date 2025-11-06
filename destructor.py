
class Employee:
    def __init__(self,name):
        self.name = name
        print(f"Employee {self.name} joined.")

    def __del__(self ):
       print(f"Employee {self.name} left the company.")

e1 = Employee("Sandhyarani")
e2 = Employee("Anuradha")

del e1
del e2
