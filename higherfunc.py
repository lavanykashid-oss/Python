# print("----------------------------map()-------------------------")

# #auto increment 
# #take func as parameter
# #iterable obj : gen iterable solution 

# def sqr(no):
#     return no*no
# l=[1,2,3,4,5]
# data=list(map(sqr,l))
# print(data)

# l=[6,7,8,9,4]
# data=list(map(lambda no:no*no,l))
# print(data)

# l=["10","20","30","40","50"]
# print(list(map(lambda x:int(x),l)))
# print(list(map(int,l)))


# print("-----------space sep---------------")
# a,b,c = map(int,input("enter then number:").split())
# print(a,b,c)

# print("-----------comma sep---------------")
# a,b,c = map(int,input("enter then number:").split(","))
# print(a,b,c)

# print("-----------array sep---------------")
# a= list(map(int,input("enter then number:").split()))
# print(a)

# print("----------------------------------------")

# l1=[1,2,3]
# l2=[7,8,9]


# def fun(x,y):
#     return x+y
# print(list(map(fun,l1,l2)))
# print(list(map(lambda x,y:x+y,l1,l2)))


# print("--------------------filter()-----------------")

# l=[1,2,3,4,5,6,7,8]

# print(list(filter(lambda no:no%2==0,l)))

# l2=["3  ", " raj  ", "       78"]
# print(list(map(int,filter(lambda x:x.strip().isdigit(),l2))))

# filterdata = filter(lambda x:x.strip().isdigit(),l2)
# print("double line:",list(map(int,filterdata)))

print("------------------enumerate()--------------------")

l=["apple","banana","pineaaple","mango"]

for i,j in enumerate(l):
    print(i,j)


for i,j in enumerate(l,start=100):
    print(i,j)

l2=[10,23,46,78,32,88,20,56]
for i,j in enumerate(l2):
    if j%2==0:
        print(i,":",j)

l2=[10,23,46,78,32,88,20,56]

for i,j in enumerate(l2):
    if j==78:
        print(i,j)

print("--------reversed--------")

l=[1,2,3,5]
for i,j in enumerate(reversed(l)):
    print(i,j)

print("-------------------reduce()----------------")

from functools import reduce
l=[1,12,3,43,5]
print("Add:",reduce(lambda x,y:x+y,l))
print("multiplication:",reduce(lambda x,y:x*y,l))

l=[1,12,3,43,5]
print("large number:",reduce(lambda x,y: x if x>y else y,l))

