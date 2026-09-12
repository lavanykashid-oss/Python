class Node:
    def __init__(self,data):
        self.data=data
        self.pre=None
        self.next=None
        
        
class DLL:
    def __init__(self):
        self.start=None
    
    def createNode(self):
        data=int(input("Enter data"))
        return Node(data) #address
    
    def insertNodeatFirst(self):
        if self.start==None:
            self.start=self.createNode()
        else:
            temp=self.createNode()
            temp.next=self.start
            self.start=temp
            self.start.next.pre=self.start 
            
    def displayNode(self):
        if self.start==None:
            print("No node available")
        else:
            s=self.start
            while s !=None:
                print(s.data,end="<-->")
                s=s.next
            print("None")
            
    def insertatLast(self):
        if self.start==None:
            self.start=self.createNode()
        else:
            s=self.start
            while s.next !=None:
                s=s.next
            s.next=self.createNode()
            s.next.pre=s
            
    def deletefromfirst(self):
        if self.start==None:
            print("No node to delete")
        else:
            s=self.start
            self.start=self.start.next
            s.next=None
            self.start.pre=None  
            
    def deletefromlast(self):
        if self.start==None:
            print("No node to delete")
        elif self.start.next==None:
            self.start=None
        else:
            s=self.start
            while s.next.next !=None:
                s=s.next
            s.next.pre=None
            s.next=None            
    
    def reverse(self):
        if self.start==None:
            print("No node available")
        else:
            s=self.start
            while s.next !=None:
                s=s.next
    
            while s!=None:
                print(s.data,end="<-->")
                s=s.pre
            
            
        
d=DLL()
# d.insertNodeatFirst()
# d.insertNodeatFirst()
# d.insertNodeatFirst()
d.insertatLast()
d.insertatLast()
d.insertatLast()
d.insertatLast()
d.displayNode()
d.deletefromfirst()
d.displayNode()
d.deletefromlast()
d.displayNode()
d.reverse()
# d.displayNode()