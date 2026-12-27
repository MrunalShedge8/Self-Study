from cab import *
import threading

try:
    CabRide.changeRate(25)
    rid=int(input("Enter rider ID: "))
    if not id:
        raise ValueError ("ID cannot be empty")
    rname=input("Enter rider name: ")
    if not rname:
        raise ValueError ("Name cannot be empty")
    elif rname.isdigit():
        raise ValueError ("Name cannot have numbers")

    dist=float(input("Enter distance: "))
    
    c1=CabRide(rid,rname,dist)
    c2=CabRide(2,"Soha",18)
    f1=c2.cal_fare()
    f2=c1.cal_fare()

    t1=threading.Thread(target=send_receipt, args=(c1.name,f1))
    t2=threading.Thread(target=send_receipt, args=(c2.name,f2))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

except InvalidDistanceError as e:
    print("Distance Error",e)

finally:
    print("Dispatch cycle closed")  
        
        
