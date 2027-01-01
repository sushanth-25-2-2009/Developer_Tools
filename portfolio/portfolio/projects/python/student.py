# Concept: class, object, constructor
class Student:
    def __init__(self, name, branch):
        self.name = name
        self.branch = branch

    def show(self):
        print("Name:", self.name)
        print("Branch:", self.branch)


s1 = Student("Vindhya", "CSE")
s1.show()
