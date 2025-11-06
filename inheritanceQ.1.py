
# Base class
class Student:
    def __init__(self, name):
        self.name = name
    
    def display_student(self):
        print("Student Name:", self.name)


# Derived class 
class Exam(Student):
    def __init__(self, name, marks):
        Student.__init__(self, name)   
        self.marks = marks
    
    def display_exam(self):
        print("Exam Marks:", self.marks)


# Another Derived class 
class Project(Student):
    def __init__(self, name, project_score):
        Student.__init__(self, name)   
        self.project_score = project_score
    
    def display_project(self):
        print("Project Score:", self.project_score)


# Hybrid class (Multiple Inheritance from Exam and Project)
class Result(Exam, Project):
    def __init__(self, name, marks, project_score):
        Exam.__init__(self, name, marks)       
        Project.__init__(self, name, project_score)  

    def display_result(self):
        self.display_student()
        self.display_exam()
        self.display_project()
        total = self.marks + self.project_score
        print("Total Score:", total)



r1 = Result("Sandhyarani", 85, 90)
r1.display_result()
