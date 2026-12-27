def cal_interest(balance,rate=0.05):
    return balance*rate
class Account:
    def __init__(self, name,balance):
        self.name=name
        self.balance=balance

    def withdraw(self,amount):
        if amount>self.balance:
            raise ValueError ("Insufficient Balance")
        self.balance-=amount
        print(f"Withdrew {amount}. New balance is: {self.balance}")


