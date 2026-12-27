from hospital import *
try:
    pid=int(input("Enter a ID: "))
    name=input("Enter name: ")
    daily_charge=int(input("Enter the daily charge: "))
    daysAdmit=int(input("Enter days admitted: "))

    p1=InPatient(pid,name,daily_charge,daysAdmit)
    p2=InPatient(102,"Raha",2000,2)
    p3=InPatient(103,"Rohan",3000,4)

    print(p1.cal_bill)

except ValueError as e:
    print("Error occured while filling in the information, Pls try again", e)

   
