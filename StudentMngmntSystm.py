from grade import calculate_grade
from datetime import datetime
class Student:
    def __init__(self, roll_no, name):
        self.roll_no=roll_no
        self.name=name
        self.__marks=0
    def set_marks(self, marks):
        if 0<=marks<=100:
            self.__marks=marks
        else:
            raise ValueError("Marks should be between 0-100")
    def get_marks(self):
        return self.__marks    
    def calculate_grade(self):
        return calculate_grade(self.__marks)   
    def __gt__(self, other):
        return self.__marks>other.__marks 
    def display(self):
        print(f"Roll.No: {self.roll_no}, Name: {self.name}, Marks: {self.__marks}, Date: {datetime.now().strftime('%Y-%m-%d')}")
s=Student(1,"Mrunal")
try:
    s.set_marks(98)
except ValueError as e:
    print(e)
s.display()
print(s.calculate_grade())

# Q5: Create a Department container class to store multiple Student objects.
# Q6: Handle invalid marks using try / except when calling set_marks().
# Q7: Use the datetime module to store each student's admission_date.
class Department:
    stuObj=[]

    def add_student(self, Student):
        self.stuObj.append(Student)


# Q9: Create a MeritStudent class inheriting from Student and override calculate_grade() (for instance, awarding "Merit" if self.get_marks() >= 85, otherwise falling back to super().calculate_grade()).
# Q10: Create a thread for report generation using time.sleep() and .join().
class MeritStudent(Student):
    def calculate_grade(self):
        if self.get_marks() >= 85:
            return "Merit"
        else:
            return super().calculate_grade()

import asyncio
class Report:
    async def generate_report(self):
        print("Generating report")  
        await asyncio.sleep(1)
        print("report generated")
asyncio.run(Report().generate_report())