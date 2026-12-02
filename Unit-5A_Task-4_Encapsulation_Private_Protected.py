class Student:
    def __init__(self, name, marks):
        self.name = name
        self._marks = marks      
        self.__fees = 5000        

    def show(self):
        print("Name:", self.name)
        print("Marks:", self._marks)
        print("Fees:", self.__fees)

s1 = Student("Rahul", 85)
s1.show()

print("Access Protected:", s1._marks)