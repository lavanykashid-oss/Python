# assign variable and get type
x = 5
y = "John"
print(type(x))
print(type(y))

#output of multiple variables
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)   #print(x + y + z) #alternate + operators


print("--------------Global Keyword--------------")

#using global keyword 

def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)



print("---------Inside Function Global Keyword------------")
#In these x inside function will be print beacuse of global keyword insdie function
x = "awesome"

def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)




#if-else 

print("-----If Statement-----")

number = 15
if number > 0:
  print("The number is positive")



print("---------If else----------")

a = 200
b = 33
if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")


print("----------elif------------")
a = 33
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")

#The elif keyword allows you to check multiple expressions for True and execute a block of code as soon as one of the conditions evaluates to True

age = 25

if age < 13:
  print("You are a child")
elif age < 20:
  print("You are a teenager")
elif age < 65:
  print("You are an adult")
elif age >= 65:
  print("You are a senior")


print("--------------Nested if Statemet---------------")

#You can have if statements inside if statements. This is called nested if statements.

x = 41

if x > 10:
  print("Above ten,")
  if x > 20:
    print("and also above 20!")
  else:
    print("but not above 20.")


age = 25
has_license = True

if age >= 18:
  if has_license:
    print("You can drive")
  else:
    print("You need a license")
else:
  print("You are too young to drive")