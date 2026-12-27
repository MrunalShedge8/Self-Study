from bank_mod import Account, cal_interest
a=None
try:
    name=input("Enter a name: ")
    if not name:
        raise NameError ("Name cannot be empty")

    balance=int(input("Enter balance: "))
    if balance<0:
        raise ValueError ("Balance cannot be negative")  

    a=Account(name,balance)
    amount=int(input("Enter amount to withdraw: "))
    a.withdraw(amount)

except ValueError as e:
    print("Error: ",e)
finally:
    if a is not None:
        interest=cal_interest(a.balance)
        print(f"Closing Balance: {a.balance} | Interest: {interest}")
