s1 = input("Enter string:")
s1 = list(s1)
print(s1)
i = 0
j = len(s1)-1

while i<j:
    temp = s1[i]
    s1[i] = s1[j]
    s1[j] = temp
    i+=1
    j-=1
print("".join(s1))

print("-------------------------------count------------------------------"  )

n = input("enter the string:")


count = 0
j = len(n)-1

for i in n:
    count+=1
print(count)

print("-------------------------------vowels------------------------------"  )

n = input("enter the string:")


count = 0


for i in n:
    if i =='a' or i =='e' or i =='o' or i =='u' or i =='i':
     count+=1
print(count)

print("-------------------------------Palindrome------------------------------"  )


s1 = input("Enter string Palindrome:")
res = s1
s1 = list(s1)
print(s1)
i = 0
j = len(s1)-1

while i<j:
    temp = s1[i]
    s1[i] = s1[j]
    s1[j] = temp
    i+=1
    j-=1
    s2="".join(s1)

if res == s2:
   print("Palindrome")
else:
   print("Not Palindrome")

print("-------------------------------special char------------------------------"  )

n = input("enter the string:")


count = 0


for i in n:
    if i =='@' or i =='#' or i =='&' or i =='*' or i =='!':
     count+=1
print(count)

print("------------------------len of string------------------------")
n = input("Enter the String:")

length = 0

for char in n:
   length+=1
print("Length Of String:",length)


print("-----------------------------Removes Space-------------------------")

s = input("Enter the String:")

result =""
for char in s:
   if char != " ":
      result = result+char
print(result)

print("-------------------------------count space------------------------------")


s = input("Enter the String:")

count = 0
for char in s:
   if char == " ":
      count+=1
print(count)