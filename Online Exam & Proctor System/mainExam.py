import threading
from exam import *
try:
    ExamSession.extendDuration(30)

    name=input("Enter name: ")
    if not name:
        raise ValueError ("Name cannot be empty")
    elif name.isdigit():
        raise ValueError ("Name cannot contain numbers")

    sub=input("Enter a subject: ")
    if not sub:
        raise ValueError ("Subject cannot be empty")

    timetaken=int(input("Enter time taken: "))
    if not timetaken:
        raise ValueError ("Time cannot be empty")

    e1=ExamSession(sname,sub,timetaken)
    e2 = ExamSession("Mrunal", "Python", 45)

    print(e1.submit_paper())
    print(e2.submit_paper())

    t1=threading.Thread(target=evaluate_paper,args=(e1.name,e1.sub))
    t2=threading.Thread(target=evaluate_paper,args=(e2.name,e2.sub))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except TimeLimitError as e:
    print("Time limit exceeded")

except ValueError:
    print("Invalid input given")

finally:
    print("Exam portal closed")    

