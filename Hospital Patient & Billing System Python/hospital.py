class InvalidDaysError(Exception):
    pass
class Patient:
    def __init__(self,pid,name,dcharge):
        self.id=pid
        self.name=name
        self.__daily_charge=0
        self.set_dailyCharge(dcharge)

    def get_dailyCharge(self):
        return self.__daily_charge

    def set_dailyCharge(self,ch):
        if ch<=0:
            raise ValueError ("Charge cannot be 0 or negative.")
        self.__daily_charge=ch 

class InPatient(Patient):
    def __init__(self,pid,name,dcharge,days_admit):
        super().__init__(pid,name,dcharge)  
        self.daysAdmit=days_admit

    def cal_bill(self):
        if self.daysAdmit<=0:
            raise InvalidDaysError ("Days should be more than 0")
        return self.daysAdmit * self.get_dailyCharge()             