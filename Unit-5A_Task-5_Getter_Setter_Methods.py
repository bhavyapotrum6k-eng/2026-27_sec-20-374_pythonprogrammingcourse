class Student:
    def __init__(self):
        self.__marks = 0

    def set_marks(self, marks): 
        self.__marks = marks

    def get_marks(self): 
        return self.__marks

s1 = Student()
s1.set_marks(85)
print("Marks:", s1.get_marks())