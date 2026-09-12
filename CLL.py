#circular


class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class  CLL:
    def __init__(self):
        self.start=None
        
    def createNode(self):
        data=int(input("Enter data"))
        return Node(data)     #address of node
    
    def insertatfirst(self):
        if self.start==None:
            self.start=self.createNode()
            self.start.next=self.start
        else:
            s=self.start
            temp=self.createNode()
            temp.next=self.start
            self.start=temp
            s1=s    
            while s.next !=s1:
                s=s.next
            s.next=self.start

    def insertatLast(self):
        if self.start == None:
            self.start=self.createNode()
            self.start.next=self.start
        else:
            s=self.start
            while s.next!=self.start:
                s=s.next
            s.next=self.createNode()

            s.next.next=self.start


                
                
    def displayNode(self):
        if self.start==None:
            print("No node available")
        else:
            s=self.start
            while True:
                print(s.data,end=" ")
                
                s=s.next
                if s==self.start:
                    break
            print()

    def deletefromfirst(self):
        if self.start==None:
            print("No node to delete")
        elif self.start.next == self.start:
            self.start=None
        else:
            s=self.start
            while s.next!=self.start:
                s=s.next
            self.start=self.start.next
            s.next = self.start


    def deletefromlast(self):
        if self.start ==None:
            print("No node to delete")
        elif self.start.next == self.start:
                self.start=None
        else:
            s=self.start
            while s.next.next!=self.start:
                s=s.next
            s.next=self.start

    def reverse(self):
        if self.start == None:
            print("No Node")
        else:
            prev = None
            
            s=self.start
            # while s.next!=self.start:
            #     s=s.next
            nextnode=s.next
            s.next=prev
            prev=s
            s=nextnode
            



        

            
            
c=CLL()
c.insertatfirst() 

c.insertatLast()
c.insertatLast()
c.insertatLast()
c.insertatLast()
c.displayNode()
# c.deletefromfirst()
# c.displayNode()
# c.deletefromlast()
# c.displayNode()