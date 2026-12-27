def validate_marks(self,marks):
        if marks<0 or marks>100:
            raise ValueError ("Marks must be positive and less than 100")        
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def get_grade(self):
        if self.marks>=40:
            return "Pass"
        else:
            return "Fail"

try:
     name=input("Enter name:")
     marks=int(input("Enter marks: "))

     s=Student(name,marks)
     print(f"{s.name} Result: {s.get_grade()}")
except ValueError as e:
    print("Error:", e)

