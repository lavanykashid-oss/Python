for i in range (1,101,1):
    if i %2!=0:
        print(i,end =" ")



print("\n-------------------------for loop reverese-------------------------")

# n = int(input("enter no:"))
# l = len(str(n))
# res=0

# for i in range(0,l,1):
#     r = n%10
#     res = res*10+r
#     n=n//10
# print(res)

print("---------------------------------------------pattern-----------------------------------------")




for i in range(0,5):
    for i in range(0,3):
        print("*", end=" ")
    print()


print("-------------------------------------------111--------------------------------------------")


n=1

for i in range(0,5):
    for j in range(0,3):
        print(n, end=" ")
    n = n+1
    print()

print("---------------------------------------123------------------------------------------------")

no=1

for i in range(0,5):
    for j in range(0,3):
        print(no, end=" ")
        no=no+1
    no = 1
    print()

print("------------------------------------------333---------------------------------------------")

n=3

for i in range(0,4):
    for j in range(0,3):
        print(n, end=" ")
    n = n-1
    print()

print("-------------------------------------------AAA--------------------------------------------")

n=65

for i in range(0,5):
    for j in range(0,3):
        print(chr(n), end=" ")
    n = n+1
    print()

print("-----------------------------------------ABC----------------------------------------------")

no=65

for i in range(0,5):
    for j in range(0,3):
        print(chr(no), end=" ")
        no=no+1
    no = 65
    print()


print("----------------------------------------ABCDEFG-----------------------------------------------")

no=65

for i in range(0,5):
    for j in range(0,3):
        print(chr(no), end=" ")
        no=no+1
    
    print()
print("----------------------------------------CCC-----------------------------------------------")

n=69

for i in range(0,5):
    for j in range(0,3):
        print(chr(n), end=" ")
    n = n-1
    print()


print("----------------------------------------*****-----------------------------------------------")


n = 5

for i in range(n, 0,-1):    #for i in range(1, n+1): 
    print("*" * i)


print("----------------------------------------*-----------------------------------------------")



for i in range(0,5):
    for i in range(0, i+1):
      print("*",end="")
    print()


print("-----------------------------double-------------------------------------------")


for i in range(0,5):
    for i in range(0, i+1):
      print("*",end="")
    print()

n = 4

for i in range(n, 0,-1):    #for i in range(1, n+1): 
    print("*" * i)

print("------------------------------------------------------------------------")



for i in range(0,6):
    for j in range(5,i,-1):
        print(" ",end="")
    for i in range(0,i):
        print("*",end="")
    print()

print("------------------------------------------------------------------------")



for i in range(0,6):
    for j in range(0,i,1):
        print(" ",end="")
    for i in range(5,i,-1):
        print("*",end="")
    print()


print("------------------------------------------------------------------------")


for i in range(0,5):
    for j in range(4,i,-1):
        print(" ",end="")

    for i in range(0,i+1):
        print("*",end="")
    for i in range(0,i):
        print("*",end="")
    print()

print("------------------------------------------------------------------------")



for i in range(0,5):
    for j in range(0,i,1):
        print(" ",end="")

    for i in range(5,i,-1):
        print("*",end="")
    for i in range(5,i,-1):
        print("*",end="")
    print()

print("------------------------------------------------------------------------")


for i in range(0,5):
    for j in range(4,i,-1):
        print(" ",end="")

    for i in range(0,i+1):
        print("*",end="")
    for i in range(0,i):
        print("*",end="")
    print()

for i in range(0,5):
    for j in range(0,i+1,1):
        print(" ",end="")

    for i in range(4,i,-1):
        print("*",end="")
    for i in range(4,i,-1):
        print("*",end="")
    print()


print("------------------------------------------------------------------------")

for i in range(1,6):
    for j in range(5,i,-1):
        print(" ",end="")
    for i in range(0,i):
        print("* ",end="")
    print()

