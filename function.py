# def add():
#     a=10
#     b=20
#     c=a+b
#     return a+b
# print(add())


# print("----------------------------------")
# def display(roll,name,city="Mumbai"):
#     print(roll)
#     print(name)
#     print(city)
# display(1,"aakansha","pune")
# display(2,"rohit")

# print("-----------------------------------")
# #function with vairable argument

# def fun(*a):
#     print(a) #tuple

# fun(10)
# fun(10,120,23,31)
# fun(98,85)

# print("-----------------------------------")

# *a,b,c = (10,20,30,40)
# print(a) #list
# print(b)
# print(c)

def fun():
    x=20 #local 
    print(x)
def fun1():
    print(x)

x=10#global
fun()
fun1()

print("--------------------------------------")

def fun2():
    laptop1=10
    laptop=1200
    shivam(laptop1)
    print("Fun2:",laptop)

def shivam(laptop1):
    laptop3=999
    print("From Shivam:", laptop1)
    print("From Shivam3:", laptop3)

def hassan():
    pass

fun2()
hassan()


print("----------------HelperFunc-----------------")

def line1000():
    def code100():
        print(100)
    code100()
line1000()

print("--------------------- function inside function----------------------")

def outer():
    print("helo i am outer")
    def inner():
        print("i am inner function")

    inner()
outer()

print("--------------------lamda----------------------")

ans=lambda no: no*no
print("square of no:",ans(5))

ans=lambda no1,no2: no1+no2
print("addition:",ans(5,9))

print("add:",(lambda no: no + 10)(12))

ans  = lambda no : "even" if no%2==0 else "odd"
print("even or odd:",ans(59))