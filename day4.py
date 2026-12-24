# list
#  student=["arun","maha","priya"]
#  print(student)


# list are ordered
#  student=[std2="maha",std1="priya"]
#  print(student)


# 
#  fruits=["apple","banana","mango","orange"]
#  print(fruits[0:])             //['apple', 'banana', 'mango', 'orange']
#  print(fruits[3:])                 //['orange']
#  print(fruits[2:])
#  output:
#  ['mango', 'orange']


# numbers
#  number=[10,20,30,40,50,60,70]
#  print(number[::2])          
#  print(number[::-2])
#  print(number[4:])
#  print(number[:3])
#  output:
#  [10, 30, 50, 70]
#  [70, 50, 30, 10]
#  [50, 60, 70]
#  [10, 20, 30]


# updating friut
#  fruits=["apple","banana","mango","orange"]
#  fruits[1]="watermelon"
#  print(fruits)
#  output:
#  ['apple', 'watermelon', 'mango', 'orange']


# sciling
#  fruits=["apple","banana","mango","orange","grapes"]
#  fruits[1:2]=["watermelon","cherry"]
#  print(fruits)
#  output:
#  ['apple', 'watermelon', 'cherry', 'orange', 'grapes']

# user input or for loop
#  fruits=["apple","mango","cherry"]
#  for i in range(len(fruits)):
#      fruits[i]=input("Enter a new fruits:")
#  print(fruits)
#  output:
#  Enter a new fruits:watermelon
#  Enter a new fruits:kivi
#  Enter a new fruits:red cherry
#  ['watermelon', 'kivi', 'red cherry']



# delete one
# #
# fruits=["apple","mango","cherry"]
#  del fruits[1]
#  print(fruits)
#  output:
#  ['apple', 'cherry']
# #delete all
# fruits=["apple","banana","mango"]
#  fruits.clear()
#  print(fruits)
#  output:[]



# append
#  fruits=["apple","mango","banana"]
#  fruits.insert(0,"cherry")
#  print(fruits)
#  output:
#  ['cherry', 'apple', 'mango', 'banana']


# extend
#  number=[10,20,30]
#  number.extend([40,50,60])
#  print(number)
#  output:
#  [10, 20, 30, 40, 50, 60]


# insert
#  alp=["A","B","C","D"]
#  alp.insert(4,"E")
#  print(alp)
#  output:
#  ['A', 'B', 'C', 'D', 'E']


# remove
#  alp=["A","B","C","D"]
#  alp.remove("D")
#  print(alp)
#  output:['A', 'B', 'C']


# pop
#  alp=["A","B","C","D"]
#  x=alp.pop()
#  print(x)
#  print(alp)
#  output:
#  ['A', 'B', 'C']


# sort ascending order
#  number=[200,500,800,300,700]
#  number.sort()
#  print(number)
#  output:
#  [200, 300, 500, 700, 800]


# sort descending order
#  number=[200,500,800,300,700]
#  number.sort(reverse=True)
#  print(number)
#  output:[800, 700, 500, 300, 200]


# sort names
#  number=["gayathri","maha","anu"]
#  number.sort(reverse=True)
#  print(number)
#  output:
#  ['maha', 'gayathri', 'anu']


# traversing list
#  student=["maha","ravi","ani","priya"]
#  for name in student:
#      print(name)
#   output:
#  maha
#  ravi
#  ani
#  priya


# for loop
#  number=[10,20,30,40,50]
#  for i in range(len(number)):
#      print(number[i])
#  output:
#  10
#  20
#  30
#  40
#  50

# while loop
#  number=[10,20,30,40,50]
#  i=0
#  while (i<len(number)):
#      print(number[i])
#      i+=1
#  output:
#  10
#  20
#  30
#  40
#  50

# sum of numbers using while loop
#  number=[10,20,30,40,50]
#  total=0
#  for num in number:
#      total=total+num
#  print("total",total)
# output:total 150



# multiple numbers
#  number=[10,20,30,40,50,60,7,90,80,35,56,20]
#  total=0
#  for num in number:
#      total=total+num
#  print("total",total)
#  output:total 570




# #name reverse
# name=input("Enter your name")
# for i in range(1,len(name)+1):
#     print(name[-i:])
# output:
# Enter your name gayathri
# i
# ri
# hri
# thri
# athri
# yathri
# ayathri
# gayathri


#largest number
# numbers=[10,45,89,23,12]
# largest=numbers[0]
# for num in numbers:
#     if num>largest:
#         largest=num
# print("largest:",largest)
# output:largest: 89


#nested list
# student=[
#     ["rahul",85,90],
#     ["Arun",75,80],
#     ["priya",95,92]
# ]
# print(student)
# # output:   
# [['rahul', 85, 90], ['Arun', 75, 80], ['priya', 95, 92]]


#changes
# student=[
#     ["rahul",85,90],
#     ["Arun",75,80],
#     ["priya",95,92]
# ]
# print(student[0])
# print(student[0][0])
# print(student[0][1])
# print(student[2][1])
# output:[['rahul', 85, 90], ['Arun', 75, 80], ['priya', 95, 92]]
# ['rahul', 85, 90]
# rahul
# 85
# 95



#nested elements ni individivl display
# student=[
#     ["rahul",85,90],
#     ["Arun",75,80],
#     ["priya",95,92]
# ]
# for std in student:
#     for value in std:
#         print(value,end=" ")
# output:
# rahul 85 90 
# Arun 75 80 
# priya 95 92 


#comparsion list
# number=[]
# for i in range(1,6):
#     number.append(i)
# print(number)
# output:[1, 2, 3, 4, 5]


#append list square
# number=[]
# for i in range(1,6):
#     for i in range(5):
#         number.append(i)
#         print("1 2 3 45",end=" ")
#     print(number)

# for i in range(1,6):
#     for i==1 or i==5:
#         print("",end=" ")
#     print()



#number even or odd
# number=[1,2,3,4,5,6,7,8,9,10]
# even=[i for i in number if i%2==0]
# print(even)
# output:
# [2, 4, 6, 8, 10]

#odd number
# number=[1,2,3,4,5,6,7,8,9,10]
# odd=[i for i in number if i%2==0+1]
# print(odd)
# output:[1, 3, 5, 7, 9]

#index
# number=[1,2,3,6,4,5]
# print(number.index(6))
# output:3


#reverse number
# number=[10,20,30,40,50]
# print(number.reverse())
# print(number)
# output:
# [50, 40, 30, 20, 10]



#duplicate function
# number=[10,20,10,30,40,20]
# unique=[]
# for num in number:
#     if num not in unique:
#         unique.append(num)
# print(unique)
# output:
# 

#smallest or largest number
# numbers=[10,45,89,23,12]
# largest=numbers[0]
# for num in numbers:
#     if num>largest:
#         largest=num
# print("largest:",largest)
# numbers=[10,45,89,23,12]
# smallest=numbers[0]
# for num in numbers:
#     if num<smallest:
#         smallest=num
# print("smallest:",smallest)
# output:largest:89
# output:smallest: 10



        #    OR
# number=[10,20,30,40,89]
# largest=number[0]
# smallest=number[0]
# for num in number:
#     if num>largest: 
#         largest=num
#     if num<smallest:
#         smallest=num
# print("largest number:",largest)
# print("smallest number:",smallest)
# output:
# largest number: 89
# smallest number: 10


#find first and second largest number
# number=[10,45,89,79,23,12]
# largest=float('-inf')
# second=float('-inf')
# for num in number:
#     if num>largest:
#         second=largest
#         largest=num
#     elif num!=largest and num>second:
#         second=num
# print("largest",largest)
# print("second",second)
# output:
# largest 89
# second 79

#test.title
# data="i like python"
# print(data.title())
# output:
# I Like Python


#swap numbers
# number=[10,0,80,90,20,0]
# print(number)

#two sum
# a=30
# b=50
# print("sum",a+b)
# output:
# sum 80   


#largest,smallest,average
# number=[10,45,89,79,23,12]
# largest=float('-inf')
# second=float('-inf')
# for num in number:
#     if num>largest:
#         second=largest
#         largest=num
    # elif num!=largest and num>second:
    #     second=num
# print("largest",largest)
# print("second",second)
# average=(largest+second)/2
# print("average",average)
# output:
# largest 89
# second 79
# average 84.0

#two sum
# number=[2,7,11,15]
# target=9
# for i in range(len(number)):
#     for j in range(i+1,len(number)):
#         if number[i]+number[j]==target:
#             print([i,j])
# output:[0,1]


# number=[128,126,247,387,496,87,29]
# largest=float('-inf')
# second=float('-inf')
# for num in number:
#     if num>largest:
#         second=largest
#         largest=num
#     elif num!=largest and num>second:
#         second=num
# print("largest",largest)
# print("second",second)
# average=(largest+second)/2
# print("average",average)


#find sum of secong largest and smallest and average numbers
# number=[128,126,247,387,496,89,29]
# largest=number[0]
# smallest=number[0]
# average=largest+smallest
# for num in number:
#     if num>largest: 
#         largest=num
#     if num<smallest:
#         smallest=num
# print("largest number:",largest)
# print("smallest number:",smallest)
# average=(largest+smallest)/2
# print("average number:",average)
# output:
# largest number: 496
# smallest number: 29
# average number: 262.5


#name python
# name=input("Enter your name")
# for i in range(1,len(name)+1):
#     print(name[:i])
# output:
# Enter your name python  
#  p
#  py
#  pyt
#  pyth
#  pytho
#  python



#prime numbers <25
# num=2
# for i in range(1,5):
#     for i in range(4-i):
#     print(" ",end=" ")

#     num+=1
#     while num<25:
#         prime=True
#         for k in range


#print prime numbers and pyramid
# primes=[]
# for i in range(2,25):
#     count = 0
#     for j in range(1,i + 1):
#         if i % j==0:
#             count+=1
#     if count == 2:
#             primes.append(i)
# print(primes)
# k=0
# for i in range(1,4):
#     print(" "*(3*(3 - i)),end="     ")
#     for j in range(1,2*i):
#         print(f"{primes[k]:<3}",end="")
#         k+=1
#     print()
# output:
# [2, 3, 5, 7, 11, 13, 17, 19, 23]
#            2  
#         3  5  7  
#      11 13 17 19 23 


#python 
# name=input("Enter your name")
# for i in range(1,len(name)+1):
#     print(name[:i])
# output:
# Enter your name python
#  p
#  py
#  pyt
#  pyth
#  pytho
#  python




#prime numbers
# num = 2
# for i in range(1,4):
#     if i == 1:
#         count = 1
#     elif i == 2:
#         count = 3
#     else:
#         count = 5
#     for j in range(3 - i):
#         print("  ",end="")
    # printed = 0
    # while printed < count:
    #     prime = True
    #     for k in range(2, num):
    #         if num % k == 0:
    #             prime = false
    #             break
    #     if prime:
    #             print(f"(num:2)",end=" ")
    #             printed += 1
    #         num += 1
    # print()