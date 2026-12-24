#coding problem
# number=[10,25,35,40]
# largest=number[0]
# for num in number:
#     if num>largest:
#         largest=num
# print("largest number:",largest)
# outpput:
# largest number: 40


#adding
# number=[2,7,11,15]
# n1=number[0]
# n2=number[1]
# for num in number:
#     n=n1+n2
# print("add:",n)
# output:
# add: 9


#search linear
# list=[10,50,60,40,30]
# k=60
# for num in list:
#     if num==60:
#         print(k,"is found")
# OUTPUT:
# 60 is found


#LINEAR SEARCH  in index number found
# number=[10,20,50,30,40]
# target=30
# found=False
# for i in range(len(number)):
#     if number[i]==target:
#         print("Element found at index:",i)
#         found=True
#         break
# if found==False:
#     print("Element not found")
# output:
# Element found at index: 3



#any string we can A2B4C5
# s = input("Enter the string:")
# result=""
# i=0
# while i<len(s):
#     if s[i].isalpha():
#         char=s[i]
#         i+=1
#         num=""
#         while i<len(s) and s[i].isdigit():
#             num +=s[i]
#             i+=1
#         count=int(num)
#         for j in range(count):
#             if j%2==0:
#                 result+=char.lower()
#             else:
#                 result+=char.upper()
# print("output:",result)
#output: aAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAazZzZzZz
#hHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHh
#HhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHh
# HhHhHhHhHhHhHhHhHhHhHhHhHhH



#swap numbers in 2 pointer
# number=[10,15,16,18,20]
# left=0
# right=len(number)-1
# while left<right:
#     number[left],number[right]=number[right],number[left]
#     left+=1
#     right-=1
# print(number)
# output:
# [20, 18, 16, 15, 10]


#palindrome using 2 pointer
# s=input("enter the name:")
# left=0
# right=len(s)-1
# while left<right:
#     if s[left]!=s[right]:
#         print("not a palindrome")
#         break
#     left+=1
#     right-=1
# else:
#     print("palindrome")
# output:
# enter the name:mam
# palindrome

#name reverse
# word=input("enter the name")
# reverse=""
# for ch in word:
#     reverse=ch+reverse
# print(reverse)
# output:
# enter the name Good Morning Students
# stnedutS gninroM dooG 


#REVERSE same down words
# word=input("Enter word:")
# print(" ".join(w[::-1] for w in word.split()))
# output:
# Enter word:Good Morning Students
# dooG gninroM stnedutS

#profit=selling price=buying price
# price=[7,1,5,2,4,6]
# max_profit=0
# for i in range(len(price)):
#     for j in range(i+1,len(price)):
#         profit=price[j]-price[i]
#         if profit>max_profit:
#             max_profit=profit
# print("maximum profit:",max_profit)
# output:
# maximum profit: 5



#sorted 2 numbers
# num1=[1,2,3,0,0,0]
# m=3
# num2=[2,5,6]
# n=3
# num1=num1[:m]+num2
# num1.sort()
# print(num1)
# output:
# [1, 2, 2, 3, 5, 6]

#2 pointer
# num1=[1,2,3,0,0,0]
# m=3
# num2=[2,5,6]
# n=3
# i=m-1
# j=n-1
# k=m+n-1
# while j>=0:
#     if i>=0 and num1[i]>num2[j]:
#         num1[k]=num1[i]
#         i-=1
#     else:
#         num1[k]=num2[j]
#         j-=1
# k-=1
# print(num1)
# output:
# [1, 2, 3, 0, 0, 2]



#duplicate values remove
# a=[1,1,2,2,3,4,4] 
# b=[]
# for i in a:
#     if i not in b:
#         b.append(i)
# print(b)
# output:
# [1, 2, 3, 4]
    #   OR

# number=[1,1,2,2,3,4,4]
# unique=[]
# for num in number:
#     if num not in unique:
#         unique.append(num)
# print(unique)   
# print(len(unique))
# output:
# [1, 2, 3, 4]
# 4



#2 pointers in duplicate 
# nums=[1,1,2,2,3,4,4]
# i=0
# for j in range(1,len(nums)):
#     if nums[i]!=nums[j]:
#         i+=1
#         nums[i]=nums[j]
# k=i+1
# print("unique elements:",nums[:k])
# print("number of unique elements:",k)
# output:
# unique elements: [1, 2, 3, 4]
# number of unique elements: 4


#butterfly pattern
# n = 5
# for i in range(1, 2*n):
#     row = i if i <= n else 2*n-i
#     for j in range(1, row+1):
#         print(2*j, end=" ")
#     print(" " * (2*(n-row)), end=" ")
#     for j in range(row, 0, -1):
#         print(2*j-1, end="  ")
#     print()








# output:
# 2                  1
# 2 4              3 1
# 2 4 6          5 3 1
# 2 4 6 8      7 5 3 1
# 2 4 6 8 10 9 7 5 3 1
# 2 4 6 8      7 5 3 1
# 2 4 6          5 3 1
# 2 4              3 1
# 2                  1





# n = 5
# for i in range(1, 2*n):
#     r = i if i <= n else 2*n-i
#     for j in range(1, r+1):
#         print(2*j, end=" ")
#     for j in range(2*(n-r)):
#         print(" ", end=" ")
#     for j in range(r, 0, -1):
#         print(2*j-1, end=" ")
#     print()





# for i in range(1,10):
#     n=min(i, 10-i)
#     left=""
#     right=""
#     for j in range(1,n+1):
#         left += str(2*j)+" "
#     for j in range(n,0, -1):
#         right+=str(2*j-1)+" "
#     print(left.ljust(11) + right.rstrip().rjust(9))


#butterfly number
for i in [1,2,3,4,5,4,3,2,1]:
    l=" ".join(map(str,[2,4,6,8,10][:i]))
    r=" ".join(map(str,[1,3,5,7,9][:i][::-1]))
    print(l+" "*(21-len(l)-len(r))+r)

# output:
# 2                   1
# 2 4               3 1
# 2 4 6           5 3 1
# 2 4 6 8       7 5 3 1
# 2 4 6 8 10  9 7 5 3 1
# 2 4 6 8       7 5 3 1
# 2 4 6           5 3 1
# 2 4               3 1
# 2                   1