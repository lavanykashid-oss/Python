# # class Node:
# #     def __init__(self, data):
# #         self.data = data
# #         self.next = None

# # a = Node(5)
# # b = Node(3)
# # c = Node(7)

# # a.next = b
# # b.next = c


# # head = a
# # # print(head.data)
# # # print(head.next.data)
# # # print(head.next.next.data)

# # def travserseLinkedList(head):
# #     curr = head 

# #     while curr!= None:
# #         print(curr.data, end=" ")
# #         curr = curr.next
        

# # #travserseLinkedList(head)

# # # insert at beginning
# # newNode = Node(4)
# # newNode.next = head
# # head = newNode

# # #travserseLinkedList(head)


# # #insertion at end
# # newNode = Node(1)

# # curr = head
# # while curr.next!=None:
# #     curr = curr.next
# # curr.next = newNode

# # #travserseLinkedList(head)


# # #insertion at kth index

# # k = 3
# # newNode = Node(6)

# # curr = head
# # for i in range(k-1):
# #     curr = curr.next
# # newNode.next = curr.next
# # curr.next = newNode

# # # travserseLinkedList(head)
 

# # #delete first node

# # head = head.next
# # # travserseLinkedList(head)

# # # delete last node

# # curr = head
# # while curr.next.next != None:
# #     curr = curr.next 

# # curr.next = None

# # # travserseLinkedList(head)


# # # delete kth node 

# # k = 2
 
# # curr = head 
# # for i in range(k-1):
# #     curr = curr.next

# # curr.next = curr.next.next
# # # travserseLinkedList(head)



# # #  circular ll

# # class Node:
# #     def __init__(self, data):
# #         self.data = data
# #         self.next = None

# # a = Node(5)
# # b = Node(3)
# # c = Node(7)

# # a.next = b
# # b.next = c
# # c.next = a


# # head = a
# # print(head.data)
# # print(head.next.data)
# # print(head.next.next.data)

# # curr = head 
# # while True :
# #     print(curr.data, end=" ")
# #     curr = curr.next
# #     if curr == head:
# #         break
# print("------------------------------------------")

# class Node:

#     def  __init__(self,data):
#         self.data = data
#         self.next = None

# class LinkedList(Node):

#     def __init__(self):
#         self.start=None

#     def createNode(self):

#         data = int((input("Enter the data:")))
#         return Node(data)


#     def insertatFirst(self):

#         if self.start == None:
#             self.start = self.createNode()
#         else:
#             temp = self.createNode()
#             temp.next=self.start
#             self.start = temp

#     def displayNode(self):

#         if self.start == None:
#             print("Empty")
#         else:
#             s = self.start
#             while s!=None:  
#                 print(s.data,end="-->")
#                 s=s.next
#             print("None")

# l = LinkedList()
# l.insertatFirst()
# l.insertatFirst()
# l.insertatFirst()
# l.displayNode()

print("---------------------------------------------------LL----------------------------------------------------------")

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class  LinkedList:
    def __init__(self):
        self.start=None
        
    def createNode(self):
        data=int(input("Enter data"))
        return Node(data)     #address of node
    
    def insertatfirst(self):
        if self.start==None:
            self.start=self.createNode()
        else:
            temp=self.createNode()
            temp.next=self.start
            self.start=temp
            
            
    def insertatlast(self):
        if self.start==None:
            self.start=self.createNode()
        else:
            s=self.start
            while s.next!=None:
                s=s.next
            s.next=self.createNode()
            
           
    def displayNode(self):
        if self.start==None:
            print("no node available to display")
        else:
            s=self.start
            while s!=None:
                print(s.data,end="-->")
                s=s.next
            print("None")    
            
    def deletefromfirst(self):
        if self.start==None:
            print("no node to delete")
        else:
            s=self.start
            self.start=self.start.next
            s.next=None
            s=None
            
    def deletefromlast(self):
        if self.start == None:
            print("no node to delete")
        elif self.start.next==None:
            self.start=None        
        else:
            s=self.start
            while s.next.next !=None:
                s=s.next
            s.next=None    

    def insertAtindex(self,index):
        if index < 1:
            print("invalid index")
        elif index == 1:
            return self.insertatfirst()
        elif index > 1:
            s=self.start
            for i in range(1,index-1):
                if s is None or s.next is None:
                    print("index out bounds")
                s=s.next
            temp=self.createNode()
            temp.next=s.next
            s.next=temp
        
        
    def deleteAtindex(self,index):
        if index < 1:
            print("invalid index")
        elif index == 1:
            return self.deletefromfirst()
        elif index > 1:
            s=self.start
            for i in range(1,index-1):
                if s is None or s.next is None:
                    print("index out bounds")
                s=s.next
            s1=s.next
            if s.next is not None:
                s.next=s.next.next
            if s.next is not None:
                s1.next = None



    def count_node(self):
        if self.start==None:
            print("No node")
        
        s = self.start
        count=0
        while s!=None:
            count+=1
            s=s.next

        print(count)

    def max_node(self):
        #19 45 99 18 111
        s=self.start

        if self.start == None:
            print("LL empty")
        if self.start.next == None:
            print(self.start.data)

        max = s.data

        while s!=None:

          if s.data >max:
            max=s.data
          s=s.next
         
        print("Max Node:",max)

    def min_node(self):

            #10 20 30 50 40
            s=self.start
    
            if self.start == None:
                print("LL empty")
            if self.start.next == None:
                print(self.start.data)

            min = s.data
            while s!=None:
    
                if s.data < min:
                    min = s.data
                s=s.next
                   
            print("Min Node:",min)


    def second_largest_node(self):
                
                s=self.start
        
                if self.start == None:
                    print("LL empty")
                if self.start.next == None:
                    print(self.start.data)

                #23 55 10 99 35
                #10 20 30 40 50 
                large = float("-inf")
                second = float("-inf")

                while s!=None:
                    if s.data>large:
                        second = large
                        large = s.data
                    elif s.data >second and s.data!=large:
                        second=s.data
                    s=s.next

                print("Second large:",second)

    
    def secondlast_node(self):
            
            s=self.start
    
            if self.start == None:
                print("LL empty")
            if self.start.next == None:
                print(self.start.data)
                
    
            while s.next.next!=None:
                s=s.next
            print("Second lastNode:",s.data)
            


    
              
            

        
              
l=LinkedList()
l.insertatfirst()
# l.insertatfirst()
# l.insertatfirst()
#l.insertatfirst()
l.insertatlast()
l.insertatlast()
l.insertatlast()
l.insertatlast()
# l.insertatlast()
# l.insertatfirst()
l.displayNode()
# l.deletefromfirst()
# l.deletefromlast()
# l.displayNode()
#l.insertAtindex(3)
#l.displayNode()
#l.deleteAtindex(3)
#l.displayNode()
l.count_node()
l.max_node()
l.min_node()
l.second_largest_node()
l.secondlast_node()
l.displayNode()