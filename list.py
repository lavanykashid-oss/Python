print("------------------------List----------------------------")

#  # dynamic, mutable, orederd, slicing, index, allow duplicate, collection of diff data
# list1 = ['hello', ' my', ' name', ' is',' lavany',' 22',999, True,20.98,{1:"lavany"},(10,20)]
# print(list1)

# list2 =[1,4,"Lavany",{1:2},True]
# print(list2)
# # print(id(list2))
# list2.append(0)
# print(list2)
# list2.remove(1)
# print(list2)
# # print(id(list2))
# # print("".join(list1))


# list2.insert(2,False)
# print(list2)

# a = [10,20,30]
# b = [10,20,30]
# c=a
# d=b.copy()
# print("------------------==---------------")
# print(a==b)
# print(a==c)
# print(a==d)
# print(b==d)
# print(b==c)
# print(d==c)

# print("-----------------is-----------------")

# print(a is b)



# print(a is c)
# print(a is d)
# print(b is d)
# print(b is c)
# print(d is c)

# print("--------------------max and min------------------")

# # n = int(input("Enter List:"))

# l=[10,20,44,53,-70]

# mini = l[0]
# maxa = l[0]
# for i in l:
#     if  i < mini:
#         mini=i
# print(mini)

# for i in l:
#     if  i > maxa:
#         maxa=i
# print(maxa)

# print("---------------------largest and second large----------------")
# l=[10,20,44,53,-70]

# mx=l[0]
# sl=l[0]

# for i in l:
#     if i>mx:
#         sl=mx
#         mx=i
#     elif i>sl and i!=mx:
#         sl=i
# print(mx)
# print(sl)

# print("------------------------list comprehensive--------------------")

# l=[1,2,3,4,5]

# l1=[]

# for i in l:
#     l1.append(i*i)
# print(l1)

# ans=[i*i for i in l]
# print(ans)

# print(ans:= [i*i for i in l])
# print(ans:= [i*i for i in [1,2,3,4,5]])
# print([i*i for i in [1,2,3,4,5]])
# print([i*i for i in range(1,6)])



# l1 = ["Nashik","Mumbai","Pune","Delhi","Nagpur"]
# print([i[0] for i in l1])

# print([i  for i in range(1,101) if i%2==0])
# print([i  for i in range(1,101) if i%2!=0])

list1 =  ["abhi","yash","rahul","aman","yash","rohit","abhi","priya"]
# freq = {}

# for name in list1:
#     if name not in freq :
#         freq[name] = 1
#     else:
#         freq[name] += 1

# print(freq)

# print("-----------------------------------------------------------------------")

# s = "I Love My Indiaa" 
# freq = {}

# for name in s:
#     if name not in freq :
#         freq[name] = 1
#     else:
#         freq[name] += 1

# print(freq)

# print("---------------------------------------------------------------------------------")




print("----------------------List Task------------------")
print("**********************************************************")

# l1 = ["rahul","Ram","Neha","Amit","Om"]
# length = 0

# for i in l1:
#     length = len(i)
#     print(i,length)
print([len(i) for i in ["rahul","Ram","Neha","Amit","Om"] ] )

print("**********************************************************")

# n = input("Enter the list:").split()
# l2=[]

# for i in n:
#     if len(i)>4:
#         l2.append(i)
# print(l2)
print([i for i in ["rahul","Ram","Neha","Amit","Om"] if len(i)>3] )

print("**********************************************************")

n = input("Enter the list:").lower()
n1 = n.split()
l3=[]
for i in n1:
    if i.startswith("a"):
        l3.append(i)

print(l3)


print("**********************************************************")

print([i for i in range(1,51) if i%3==0])

print("**********************************************************")

print("Even:",[i for i in range(1,21) if i%2==0])
print("Odd:",[i for i in range(1,21) if i%2!=0])

