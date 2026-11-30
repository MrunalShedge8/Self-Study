class Node:
    def __init__(self,value):
        self.data=value
        self.next=None
class LL:
    def __init__(self):
        self.head=None

    def append(self, new_node):
        if self.head == None:
            self.head=new_node
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=new_node

    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                temp=temp.next
                p=p+1
            new_node.next=temp.next
            temp.next=new_node
    def delete(self,value):
        temp=self.head
        prev=None
        if temp.data==value:
            self.head=self.head.next
        else:
            while(temp.data!=value and temp):
                prev=temp
                temp=temp.next
                if temp==None:
                    print("Value not present")
                    return
            prev.next=temp.next
            temp=None

    def display(self):
        print("List elements: ")
        temp=self.head
        while(temp):
            print(temp.data,end=" ")
            temp=temp.next

l=LL()
l.append(Node(10))
l.append(Node(20))
l.append(Node(100))
l.append(Node(105))
l.display()
l.insert(Node(15),1)
l.display()
l.delete(15)
l.display()