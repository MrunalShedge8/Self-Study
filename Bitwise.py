n=int(input("Enter a number: "))
pos=int(input("Enter postion: "))
bit=int(input("Enter bit: "))

result=(n & ~(1<<pos))
print("Updated Num: ",result)
print("Binary: ",bin(result)[2:])