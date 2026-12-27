import time
class TimeLimitError(Exception):
    pass

def proctor_alert(func):
    def wrapper(*args,**kwargs):
        print("[PROCTOR] Verifying submission...")
        return func(*args,**kwargs)
    return wrapper

class ExamSession:
    maxtime_mins=60

    def __init__(self,sname,sub,timetaken):
        self.name=sname
        self.sub=sub
        self.timetaken=timetaken
        if timetaken<=0:
            raise ValueError ("Time taken must be greater than 0")
        elif timetaken>self.maxtime_mins:
            raise TimeLimitError ("Exceeded exam duration")

    @classmethod
    def extendDuration(cls,extra_mins):
        if extra_mins<=0:
            raise ValueError ("Mins cannot be less than or equal to 0")
        cls.maxtime_mins+=extra_mins

    @proctor_alert
    def submit_paper(self):
        return(f"Student name: {self.name}. Submitted subject {self.sub} in {self.timetaken} mins")

def evaluate_paper(sname,sub):
    time.sleep(1)
    print(f"Evaluation complete for {sname}, Subject: {sub}")        

