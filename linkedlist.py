class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

a = Node(5)
b = Node(3)
c = Node(7)

a.next = b
b.next = c

head = a
# print(head.data)
# print(head.next.data)
# print(head.next.next.data)

def travserseLinkedList(head):
    curr = head 

    while curr!= None:
        print(curr.data, end=" ")
        curr = curr.next
        

#travserseLinkedList(head)

# insert at beginning
newNode = Node(4)
newNode.next = head
head = newNode

#travserseLinkedList(head)


#insertion at end
newNode = Node(1)

curr = head
while curr.next!=None:
    curr = curr.next
curr.next = newNode

#travserseLinkedList(head)


#insertion at kth index

k = 3
newNode = Node(6)

curr = head
for i in range(k-1):
    curr = curr.next
newNode.next = curr.next
curr.next = newNode

# travserseLinkedList(head)
 

#delete first node

head = head.next
# travserseLinkedList(head)

# delete last node

curr = head
while curr.next.next != None:
    curr = curr.next 

curr.next = None

# travserseLinkedList(head)


# delete kth node 

k = 2
 
curr = head 
for i in range(k-1):
    curr = curr.next

curr.next = curr.next.next
# travserseLinkedList(head)



#  circular ll

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

a = Node(5)
b = Node(3)
c = Node(7)

a.next = b
b.next = c
c.next = a


head = a
print(head.data)
print(head.next.data)
print(head.next.next.data)

curr = head 
while True :
    print(curr.data, end=" ")
    curr = curr.next
    if curr == head:
        break