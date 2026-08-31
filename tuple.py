print("-----------------------Tuple-----------------")
tuple1 = ("helo",123,True,59.7,222)
print(tuple1)
print(len(tuple1))
print(tuple1[2:4])
print(tuple1.count(123))
print(tuple1.index(123))
print(tuple1[0])


print("-----------------------STRING--------------------")
#STRING

name = "I love India "
name += "VeryMuch"
print(len(name))
print(name)
print(name[-2])

print("-----------------------------------------")

print(name.lower())
print(name.upper())
print(name.capitalize())
print(name.replace("i","y"))
print(name.count("e"))
print(name.replace("love","prem"))

print("--------------------------------------------------")

s = "Hello World"

print(s.replace("Hello", "hieee"))
print(s.startswith("hello"))
print(s.startswith("Hello"))
print(s.endswith("World"))
print(s.endswith("hiii"))
print(s.index("o"))
print(s[2:5])
print(s[2:9:2])

print("------------------------------------------------")


s = "           lavany  kashid   "
s=s.strip()
print(s)

s = "hello my name is lavany"
print(list(s))

print(s.split(" "))
print(s.split("a"))

print("----------------------------------------------------")
 
list1 = ['hello', ' my', ' name', ' is',' lavany',' 22']
print("".join(list1))
