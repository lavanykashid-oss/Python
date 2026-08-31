# # a=100
# # b=45
# # c=3999

# # if a > b and a > c:
# #     print("a is great")
# # elif b > a and b > c:
# #     print("b is greater")

# # else:
# #     print("c is greater")



# # a = int(input("Enter number:"))

# # if a == 0:
# #     print("zero")
# # elif a < 0:
# #     print("negative")

# # else:
# #     print("Postive")

# # a=int(input("Enter the no:"))
# # if (a%3==0) and (a%5==0):
# #     print("Completele divisble")

# # else:
# #     print("Noooo")



# # n = 5
# # while n:
# #     print("Lavany")
# #     n = n - 1

# # i = 1 
# # while i<=5:
# #     print("hie")
# #     i+=1
# # else:
# #     print("bye")

# # for i in range(1,11,1):
# #     print("Aakansha")



# n = 1
# while n<=100:
#     if n%2 == 0:
#         print("even :",n)
#     n+=1

# n = 1
# while n<=100:
#     if n%2 != 0:
#         print("odd :",n)
#     n+=1

# print("-------------------reverse------------")

# n = int(input("Enter the no:"))
# x =len(str(n))

# res = 0
# while x :
#     r = n %10
#     res = res*10+r
#     n=n//10
#     x=x-1
# print(res)


# print("-------------------------sum of number------------------")
# n = int(input("Enter the no:"))
# x =len(str(n))
# add = 0

# while x :
#     r = n %10
#     add = add + r
#     n=n//10
#     x=x-1
# print(add)


# print("-------------------------table of 4-------------------")


# for i in range(0,41,4):
#     print(i)


# print("----------------------------count--------------------------")

# n = int(input("Enter no:"))
# d = 0
# while n:
#     n=n//10
#     d = d+1

# print(d)


# print("------------------------palindrome-------------------")

# n = int(input("Enter the Number:"))
# res = 0
# num = n

# while n:
#     r = n%10
#     res = res*10 +r
#     n=n//10

# if res == num:
#     print("palindrome")
# else:
#     print("Not palindrome")


# print("----------------------factorial-----------------")

# n = int(input("Enter the number:"))
# fact = 1
# i = 1
# while i<=n:
#     fact = fact * i
#     i = i + 1
# print(fact)


# print("-----------------------count even digit-----------------------------")

# n = int(input("enter the no:"))

# count = 0

# while n > 0:
   

#     if n%2 == 0:
#         count+=1
#     n=n//10

# print("even digits:",count)

# n = int(input("enter the no:"))

# count = 0

# while n > 0:
    

#     if n%2 != 0:
#         count+=1
#     n=n//10

# print("odd digits:",count)


# print("--------------prime number------------------")

# n = int(input("Enter the Number:"))

# i = 2
# is_Prime = True

# if n <= i:
#     is_Prime = False
# else:
#     while n > i :
#         if n % i != 0:
#           is_Prime = True
#           break
#         i = i + 1 
# if is_Prime :
#     print("prime")
# else:
#     print("not prime")



n = 2
while n <= 100:
    i = 2
    is_Prime=True

    while i<n:
        if n % i ==0:
           is_Prime = False
           break
        i = i + 1
    if is_Prime:
        print(n)
    n = n + 1




print("---------------------------largest and smallest-----------------------------")

n = int(input("enter the no:"))

largest = 0
smallest = 9

while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    n = n // 10

print("Largest digit:", largest)
print("Smallest digit:", smallest)


print("---------------Find First digit----------------------")

n = int(input("Enter the number:"))

#n =532

while n > 10:
   
    n = n // 10
    first = n

print(first)