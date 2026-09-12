
# st = []

# st.append(8)
# st.append(4)
# st.append(9)
# st.append(77)
# print(st)



# print(st[-1])
# print(st.pop())
# print(st[-1])
# print(len(st)==0)






# class Stack:
#     def __init__(self):
#         self.st = []

#     def push(self,x):
#         self.st.append(x)

#     def pop(self):
#         if len(self.st) == 0:
#             return -1
        
#         x = self.st[-1]
#         self.st.pop()
#         return x
    
#     def top(self):
#         if len(self.st) == 0:
#             return -1 
#         return self.st[-1]
    
#     def size(self):
#         return len(self.st)

#     def display(self):
#         if len(self.st)== 0:
#             return -1
#         print(self.st)


# stack = Stack()

# stack.push(5)
# stack.push(9)
# stack.push(3)
# stack.push(1)

# print(stack.top())
# print(stack.display())
# print(stack.pop())
# print(stack.top())
# print(stack.display())






# # class Node:
# #     def __init__(self,data):
# #         self.data = data
# #         self.next = None


# # class Stack:
# #     def __init__(self):
# #         self.top = None
# #         self.length = 0

# #     def push(self,x):
# #         self.length+=1
# #         if self.top is None:
# #            self.top = Node(x)
# #            return
# #         else:
# #             newNode = Node(x)
# #             newNode.next = self.top
# #             self.top = newNode

# #     def pop(self):
# #         if self.top == None:
# #            return -1
# #         self.length-=1
# #         x = self.top.data
# #         self.top = self.top.next 
# #         return x
    
# #     def getTop(self):
# #         if self.top == None:
# #             return -1
# #         return self.top.data
    
# #     def size(self):
# #         return self.length
    

# # stack = Stack()

# # stack.push(5)
# # stack.push(9)
# # stack.push(3)
# # stack.push(1)

# # print(stack.size())
# # print(stack.pop())
# # print(stack.getTop())








print("------------------------------------ stack in LL--------------------------------")

class Stack:

    def __init__(self,cap):
        self.stack= [None]*cap
        self.cap = cap
        self.top=-1

    def push(self,data):
        if self.isFull():
            print("No space")
        else:
            self.top+=1
            self.stack[self.top]=data
            print(data,"inserted...")
        

    def pop(self):
        if self.isempty():
            print("Stack enpty")                         #12 26 17 18 91 
        else:                                            #             |            
            x=self.stack[self.top]                       #            top
            self.stack[self.top]=None
            self.top-=1
            print(x,"Deleted")

    def peek(self):
        print(self.stack[self.top])

    def display(self):

        print(self.stack)

    def isempty(self):
        return self.top==-1
        

    def isFull(self):
        return self.top==self.cap-1

s=Stack(5)
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.display()
s.peek()
s.display()
s.pop()
s.display()
s.isempty()
s.push(99)
s.push(98)
s.push(119)
s.display()

print("----------------------------------------stack using queue-----------------------")


class StackusingQueue():

    def __init__(self):
        self.que=[]

    def push(self,data):
        self.que.append(data)
        print(data, "inserted..")
        for i in range(len(self.que)-1):
            x=self.que.pop(0)
            self.que.append(x)


    def pop(self):
        if len(self.que)==0:
            print("Empty queue")
        else:
            x=self.que.pop(0)
            print("\n",x,"is deleted")

    def display(self):

        if len(self.que)==0:
            print("Emptyy")

        else:
            for i in self.que:
                print(i,end=" ")

s1=StackusingQueue()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)
s1.display()
s1.pop()
s1.display()

