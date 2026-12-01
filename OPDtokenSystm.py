# A clinic manages walk-in patients using a queue so that patients are consulted strictly in the order they arrive.
class Patient:
    def __init__(self,value):
        self.data=value
        self.next=None
class Clinic:
    def __init__(self):
        self.front=None
        self.rear=None

# Generate and add a new patient token number to the queue when a patient registers.
    def add(self,tokeno):
        new_node=Patient(tokeno)
        if self.front is None:
            self.front=self.rear=new_node
            return
        self.rear.next=new_node
        self.rear=new_node
# Call the next patient in line for consultation and display their token number.
    def nextpatient(self):
        if self.rear is None:
            print("Queue is empty")
            return
        temp=self.front
        self.front=temp.next
            
# Display all waiting patient token numbers in order.
    def display(self):
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next

c=Clinic()
c.add(101)
c.add(102)
c.add(103)
c.display()  
print("\nAfter enqueue:")      
c.nextpatient()
c.display()        
