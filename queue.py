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

# class Node:
#     def __init__(self,data):
#         self.data = data
        
#         self.next = None

# class Queue:
#     def __init__(self):
#         self.front = None
#         self.rear = None 
#         self.length = 0

#     def push (self, x):
#         newNode = Node(x)
#         self.length+=1
#         if self.front is None:
#             self.front = newNode
#             self.rear = newNode
#         else:
#             self.rear.next = newNode
#             self.rear = newNode

#     def pop(self):
#         if self.front is None:
#             return -1
        
#         x = self.front.data
#         self.front = self.front.next
#         self.length-=1
#         if self.front is None:
#             self.rear = None
#         return x
    
#     def getFront(self):
#         if self.front is None:
#             return -1
#         return self.front.data
    
#     def getsize(self):
#         return self.length
    


# queue = Queue()

# queue.push(9)
# queue.push(4)
# queue.push(8)

# print(queue.getFront())
# queue.pop()
# print(queue.getFront())
# print(queue.getsize())

#queue using list(fixed size)

print("------------------------------general queue-----------------------------")

class Queue:
    def __init__(self,cap):
        self.cap=cap 
        self.que=[None]*cap
        self.front=-1
        self.rear=-1
        
    def enqueue(self,data):
        if self.isfull():
            print("queue is full")
        elif self.front==-1:
            self.front=0
            self.rear=0
            self.que[self.rear]=data
            print(data,"is inserted..")
        else:
            self.rear+=1
            self.que[self.rear]=data
            print(data,"is inserted..")        
    
    def dequeue(self):
        if self.isEmpty():
            print("Queue is empty")
        else:
            x=self.que[self.front]
            self.que[self.front]=None
            print(x,"is deleted")
            self.front+=1
            
    def isfull(self):
        return self.rear==self.cap-1;
    
    def isEmpty(self):
        return self.front==-1;
    
    def display(self):
        print(self.que)
        
q=Queue(5)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)
q.display()
q.enqueue(60)
q.dequeue()
q.dequeue()
q.display()
q.enqueue(70)
q.display()

print("-------------------------------------circular queue------------------------------------")
class CQueue:
    def __init__(self,cap):
        self.cap=cap 
        self.que=[None]*cap
        self.front=-1
        self.rear=-1
        
    def enqueue(self,data):
        if self.isfull():
            print("queue is full")
        elif self.front==-1:
            self.front=0
            self.rear=0
            self.que[self.rear]=data
            print("\n",data,"is inserted")
        else:
            self.rear=(self.rear+1)%self.cap 
            self.que[self.rear]=data
            print("\n",data,"is inserted")  
            
    def dequeue(self):
        if self.isEmpty():
            print("queue is empty")
        else:
            x=self.que[self.front]
            self.que[self.front]=None
            if self.front==self.rear:
                self.front=-1
                self.rear=-1
            else: 
                self.front=(self.front+1)%self.cap
            print("\n",x,"is deleted")  
            
    def display(self):
        i=self.front
        while True:
            print(self.que[i],end=" ")
            if i==self.rear:
                break
            i=(i+1)%self.cap
        
        
    def isfull(self):
        return (self.rear+1)%self.cap==self.front
    
    def isEmpty(self):
        return self.front==-1
    
c=CQueue(5)
c.enqueue(10)
c.enqueue(20)
c.enqueue(30)
c.enqueue(40)
c.enqueue(50)
c.display()
c.enqueue(60)
c.dequeue()
c.dequeue()
c.display()
c.enqueue(70)
c.display()


print("\n-----------------------------------------Pririotiy Queue-------------------------------")
# PQ
class PQ:
    def __init__(self):
        self.pque=[]
        
    def enqueue(self,data,pr):
        self.pque.append((pr,data))
        self.pque.sort(key=lambda x:x[0])
        
    def display(self):
        print(self.pque)
        
p=PQ()
p.enqueue(30,4)
p.enqueue(280,2)
p.enqueue(31,1)
p.enqueue(45,2)
p.enqueue(43,5)
p.display()