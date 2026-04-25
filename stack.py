
# st = []

# # st.append(8)
# # st.append(4)
# # print(st)

# # st.pop()
# # print(st)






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


# stack = Stack()

# stack.push(5)
# stack.push(9)
# stack.push(3)
# stack.push(1)

# print(stack.pop())
# print(stack.top())
# print(st)





# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None


# class Stack:
#     def __init__(self):
#         self.top = None
#         self.length = 0

#     def push(self,x):
#         self.length+=1
#         if self.top is None:
#            self.top = Node(x)
#            return
#         else:
#             newNode = Node(x)
#             newNode.next = self.top
#             self.top = newNode

#     def pop(self):
#         if self.top == None:
#            return -1
#         self.length-=1
#         x = self.top.data
#         self.top = self.top.next 
#         return x
    
#     def getTop(self):
#         if self.top == None:
#             return -1
#         return self.top.data
    
#     def size(self):
#         return self.length
    

# stack = Stack()

# stack.push(5)
# stack.push(9)
# stack.push(3)
# stack.push(1)

# print(stack.size())
# print(stack.pop())
# print(stack.getTop())






# class Queue:
#     def __init__(self):
#         self.q = []
#         self.front = -1


#     def push(self,x):
#         if self.front ==-1:
#             self.front = 0 
#         self.q.append(x)

#     def pop(self):
#         if len(self.q) ==0:
#             return-1
#         x = self.q[self.front]
#         self.front+=1
#         if self.front == len(self.q):
#             self.front =-1
#             self.q=[]
#         return x
        
    
#     def getFront(self):
#         if len(self.q) == 0:
#             return -1 
#         return self.q[self.front]
    
#     def size(self):
#         if self.front ==-1:
#          return 0
#         return len(self.q) - self.front
    


# queue = Queue()

# queue.push(5)
# queue.push(9)
# queue.push(7) 
# queue.push(3)

# print(queue.getFront())
# queue.pop()
# print(queue.getFront())
# print(queue.size())




#Linked List implementation of queue

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None 
        self.length = 0

    def push (self, x):
        newNode = Node(x)
        self.length+=1
        if self.front is None:
            self.front = newNode
            self.rear = newNode
        else:
            self.rear.next = newNode
            self.rear = newNode

    def pop(self):
        if self.front is None:
            return -1
        
        x = self.front.data
        self.front = self.front.next
        self.length-=1
        if self.front is None:
            self.rear = None
        return x
    
    def getFront(self):
        if self.front is None:
            return -1
        return self.front.data
    
    def getsize(self):
        return self.length
    


queue = Queue()

queue.push(9)
queue.push(4)
queue.push(8)

print(queue.getFront())
queue.pop()
print(queue.getFront())
print(queue.getsize())