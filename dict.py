print("-----------------DICT-----------------")

dict1 = {1:"abhinav", "hello":100, 10.21:"helo", "key":True}
print(dict1)
print(type(dict1))
print(len(dict1))
print(dict1[1])
print(dict1[10.21])
print(dict1["hello"])

print("-----------------------------------------------------")

dict1 = {1:"lk",2:"yash",3:"rohit",4:"priya",5:"rohit"}
print(dict1)
dict1[6]="lk"
print(dict1)

dict1.update({1:"abhishek",9:"yuvi"})
print(dict1)

dict1.pop(2)
del dict1[1]
print(dict1)

print(dict1.get(3))
print(dict1[6])


dict2 = dict1.copy()
dict2[100] = "hello"
print(dict1)
print(dict2)

print("-----------------------------------------------------------------------------------")

#dict1.clear()


print(dict1.items())
for key,value in dict1.items():
    print(key,value)

print("---------------------Sep key Value----------------")

print(dict1.keys())
for key in dict1.keys():
    print(key)


print("----------------------------------XXXXXX-----------------------------------")

print(dict1.values())
for value in dict1.values():
    print(value)

print("-------------------------------------Dict 2.0--------------------------------------------")


student = {
    "roll":112,
    "name":"rohit",
    "city":"mumbai",
    "age":21
}
print(student)

student['gender']="Male"
print(student)
student['city']="Pune"
print(student)


if "rohit" in student.values():
    print("Yes Present")
else:
    print("No")

if "names" in student.keys():
    print("Yes Present")
else:
    print("No")


for i in student.keys():
    print(i)
print("----------------")
for i in student:
    print(student[i])


print("---------------key:value---------------")
for i in student:
    print(i,":",student[i])

a=10,20
print(a)

print("---------------.items()--------------")

for i,j in student.items():
    print(i,j)

print("--------------------------dict comprehensive-----------------")

d={i:"even:" if i%2==0 else "odd:" for i in range(1,11)}
print(d)