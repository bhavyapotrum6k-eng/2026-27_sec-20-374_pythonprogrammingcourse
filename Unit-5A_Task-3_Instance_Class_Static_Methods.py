class Student:
    school = "ABC School"

    def __init__(self, name):
        self.name = name

    def show(self):  
        print(self.name)

    @classmethod
    def show_school(cls): 
        print(cls.school)

    @staticmethod
    def greet(): 
        print("Hello!")

s1 = Student("Rahul")
s1.show()
Student.show_school()
Student.greet()