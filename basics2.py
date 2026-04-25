#While Loop
i = 1
while i < 6:
  print(i)
  i += 1

#break 
#With the break statement we can stop the loop even if the while condition is true
print("----------------Break statement---------------")

i = 1
while i < 6:
  print(i)
  if i == 3:
    break
  i += 1

print("-------------Continue statement--------------")
# Create the i variable
i = 0

# While loop: print 1-5 skip 3 with continue
while i < 6:
  i += 1
  if i == 3:
    continue
  print(i)

print("---------------For Loop using break-------------")
#Exit the loop when x is "banana"
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)
  if x == "banana":
    break
  
print("--------------------------------")
#Exit the loop when x is "banana", but this time the break comes before the print

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    break
  print(x)


print("----------Nested For loop-----------")

adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)


print("-----------------------------------")

n = 5
total = 0

for i in range(1, n+1):
    total += i

print("Sum =", total)

print("----------pattern-------------")
n = 5

for i in range(n, 0,-1):    #for i in range(1, n+1): 
    print("*" * i)

print("-------------------------------")

n = 5
i = 1

while i <= n:
    print("*" * i)
    i += 1



def my_function():
  print("Hello from a function")

my_function()

print("---------Operators-------------")

x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x ** y)
print(x // y)

print("--------------Comaparison Opeartor-------------")

x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)


print("----------is and  is not opeartor------------")

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)

print("---------------------")

x = ["apple", "banana"]
y = ["apple", "banana"]

print(x is not y)

