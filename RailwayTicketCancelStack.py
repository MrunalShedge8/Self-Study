# A railway reservation system maintains recently booked tickets using a stack.
# The latest booking is cancelled first.
class Ticket:
    def __init__(self, tID):
        self.tID=tID
        self.next=None
class RailwayReservation:
    def __init__(self):
        self.top=None

# 1.	Push a ticket ID whenever a ticket is booked.
    def push(self,tID):
        new_node=Ticket(tID)
        new_node.next=self.top
        self.top=new_node
        print(f"Ticket {tID} booked!")

# 2.	Display all booked ticket IDs.
    def display(self):
        temp=self.top
        while temp:
            print(f"Ticket Ids are as follows: {temp.tID}")
            temp=temp.next    

# 3.	Cancel the most recently booked ticket.
    def cancel(self):
        temp=self.top
        print(f"Latest ticket cancelled{temp.tID}")
        self.top=self.top.next
        temp=None

# 4.	Display the cancelled ticket ID.:

# 5.	Search for a particular ticket ID.
    def search(self, target):
        temp=self.top
        while temp:
            if temp.tID==target:
                print(f"Ticket ID {temp.tID} found!")
                return
            temp=temp.next
        print("Ticket not found")

# 6.	Display the total number of booked tickets.
    def total(self):
        count=0
        temp=self.top
        while temp:
            count=count+1
            temp=temp.next
        print(f"Total number of tickets are {count}")    

t=RailwayReservation() 
t.push(101)   
t.push(102)       
t.push(103)
t.push(104)     
t.display()
t.cancel()
t.search(102)
t.total() 