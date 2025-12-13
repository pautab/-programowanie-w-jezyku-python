class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        average = sum(self.marks) / len(self.marks)
        return average > 50

student1 = Student("Ola", [80, 70, 60])
student2 = Student("Marek", [20, 30, 40])
print(student1.is_passed())    #True
print(student2.is_passed())    #False

