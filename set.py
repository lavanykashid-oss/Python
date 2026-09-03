
print("-----------------Set------------------")
set1 = {2,3,"hello",2,"lk",2,"hello",55}
print(set1)
print(len(set1))

set1.add(100)
print(set1)
set1.discard("lk")
set1.remove(2)
print(set1)

print("-----------------------------------------------")

set1 = {'hello',3,5,'lk'}

if 3 in set1:
    print(True)
else:
    print(False)

x=set1.clear()
print(x)

print("---------------------------copy------------------------------")

set1 = {1,2,3}
set2 = set1.copy()

set2.add(4)
print(set1)
print(set2)

print("-------------------------------operation on sets------------------------------------")
 
set1 = {1,4,5,9,3}
set2 = {8,6,1,3,2,0}

print(set1.union(set2))
print(set1|set2)

print(set1&set2)
print(set1.intersection(set2))


print(set1-set2)
print(set1.difference(set2))


print(set1^set2)
print(set2.symmetric_difference(set1))

print("--------------------set 2.0--------------------------")

# print("-----------------DICT-----------------")

# dict1 = {1:"abhinav", "hello":100, 10.21:"helo", "key":True}
# print(dict1)
# print(type(dict1))
# print(len(dict1))
# print(dict1[1])
# print(dict1[10.21])
# print(dict1["hello"])

# print("-----------------------------------------------------")

# dict1 = {1:"lk",2:"yash",3:"rohit",4:"priya",5:"rohit"}
# print(dict1)
# dict1[6]="lk"
# print(dict1)

# dict1.update({1:"abhishek",9:"yuvi"})
# print(dict1)

# dict1.pop(2)
# del dict1[1]
# print(dict1)

# print(dict1.get(3))
# print(dict1[6])


# dict2 = dict1.copy()
# dict2[100] = "hello"
# print(dict1)
# print(dict2)

# print("-----------------------------------------------------------------------------------")

# #dict1.clear()


# print(dict1.items())
# for key,value in dict1.items():
#     print(key,value)

# print("---------------------Sep key Value----------------")

# print(dict1.keys())
# for key in dict1.keys():
#     print(key)


# print("----------------------------------XXXXXX-----------------------------------")

# print(dict1.values())
# for value in dict1.values():
#     print(value)

# print("---------------------------------------------------------------------------------")

# list1 =  ["abhi","yash","rahul","aman","yash","rohit","abhi","priya"]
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

