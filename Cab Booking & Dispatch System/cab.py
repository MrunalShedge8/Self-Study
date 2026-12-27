import time
import threading
class InvalidDistanceError(Exception):
    pass

def fare_logger(func):
    def wrapper(*args,**kwargs):
        print("[LOG] Calculating cab fare...")
        return func(*args,**kwargs)
    return wrapper

class CabRide:
    rate_per_km=20

    def __init__(self,rid,rname,dist):
        if dist <= 0:
            raise InvalidDistanceError("Distance must be greater than 0.")
        self.id=rid
        self.name=rname
        self.distance=dist     

    @fare_logger
    def cal_fare(self):
        return self.distance*CabRide.rate_per_km

    @classmethod
    def changeRate(cls,new_rate):
        if new_rate<=0:
            raise ValueError ("Rate cannot be 0 or less.")
        cls.rate_per_km=new_rate

def send_receipt(rname,fare):
    time.sleep(1)
    print(f"Receipt of {fare} sent to {rname}")
