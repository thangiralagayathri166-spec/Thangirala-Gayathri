#function 
# def welcome():
#     print("Welcome to python class")
# welcome()
# output:
# Welcome to python class


#addition two numbers
# def add():
#     a=20
#     b=30
#     result=a+b
#     print("Addition:",result)
# add()
# output:
# Addition: 50

#math()
# def math():
#     a=20
#     b=30
#     result1=a+b
#     result2=a-b
#     result3=a*b
#     result4=a/b
#     print("Addition:",result1)
#     print("Substract:",result2)
#     print("multiple:",result3)
#     print("division:",result4)
# math()
# output:
# Addition: 50
# Substract: -10
# multiple: 600
# division: 0.6666666666666666

#even or odd number in function
# def even_odd():
#     i=int(input("enter the number"))
#     if i%2==0:
#         print("even")
#     else:
#         print("odd")
# even_odd()
# output:
# enter the number6
# even



# def greet(name):
#     print("good morning:",name)
# greet("maha")
# greet("mahi")
# output:
# good morning: maha
# good morning: mahi

#students function
# def student(name,marks):
#     print("student name:",name)
#     print("student marks:",marks)
# student("maha",85)
# student("mahi",98)
# output:
# student name: maha
# student marks: 85
# student name: mahi
# student marks: 98


#add print function
# def add(a,b):
#     print(a+b)
# result=add(10,20)
# print("result:",result)
# output:
# 30
# result: None

#return function
# def add(a,b):
#     return a+b
# result=add(10,20)
# print("result:",result)
# output:
# result: 30


#square 
# def square(a):
#     return a*a
# result=square(25)
# print("result:",result)
# output:
# result: 625
    #  or
# def square(num):
#     return num*num
# result=square(5)
# print(result)
# print(result+10)
# print(result+2)
# output:result: 625
# 25
# 35
# 27


#default argument
# def greet(name="student"):
#     print("hello",name)
# greet()
# greet("mahi")
# greet("uma")
# output:
# hello student
# hello mahi
# hello uma


#keyword argument
# def student(name,age,marks):
#     print("name:",name)
#     print("age:",age)
#     print("marks:",marks)
# student(marks=99,name="mahi",age=21)
# output:
# name: mahi
# age: 21
# marks: 99


#args
# def add(*number):
#     print(number)
# add(10,20,30)
# output:
# (10, 20, 30)

#index
# def add(*number):
#     print(number[0])
#     print(number[2])
# add(10,20,30)
# output:
# 10
# 30

#for loop
# def add(*number):
#     for i in range(len(number)):
#         print(number[i])
# add(10,20,30)
# # output:
# 10
# 20
# 30

#average numbers
# def average(*marks):
#     total=0
#     for mark in marks:
#         total+=mark
#     avg=total/len(marks)    
#     return avg
# print("average:",average(80,90,95,86,76))
# output:
# average: 85.4


#**kwargs
# def student(**kwargs):
#     print(kwargs)
# student(name="mahi",age=20,marks=90,city="banglore",course="pthon")
# output:
# {'name': 'mahi', 'age': 20, 'marks': 90, 
# 'city': 'banglore', 'course': 'pthon'}



#key value in pairs
# def student(**kwargs):
#     print("name:",kwargs["name"])
#     print("age:",kwargs["age"])
#     print("city:",kwargs["city"])
# student(name="mahi",age=20,city="benglore")
# output:
# name: mahi
# age: 20
# city: benglore

# #
# def student_details(**marks):
#     for key in student_details:
#         print(key,":",value)
# student_details(
#     name="mahi",age=20,course=python,college=ABCcollege,marks=90)

#shopping bills
# def shopping_bill(**cart):
#     total=0
#     for cart,price in cart.items():
#         print(cart,":",price)
#         total+=price
#         print("Total Bill:",total)
# shopping_bill(laptop=50000,mouse=3000,keyboard=1200,total_bill=65000)
# output:
# laptop : 50000
# Total Bill: 50000
# mouse : 3000
# Total Bill: 53000
# keyboard : 1200
# Total Bill: 54200
# total_bill : 65000
# Total Bill: 119200

#lambda function
# def square(num):
#     return num*num
# print(square(5))
# output:
# 25


#mutiplication
# square=lambda num:num*num
# print(square(5))
# output:25


#addition
# add=lambda a,b:a+b
# print(add(2,3))
# output:5

#even number
# add=lambda a,b:a+b 
# print(add(10,20))
# check=lambda num:"even" if num%2==0 else "odd"
# print(check(10))
# print(check(7))
# output:
# 30
# even
# odd


#largest number
# largest=lambda a,b:a if a>b else b 
# print(largest(10,20))
# output:20

#map use append function
# number=[10,20,30,40,50]
# result=[]
# for num in number:
#     result.append(num+5)
# print(result)
# output:
# [15, 25, 35, 45, 55]

#map using function
# number=[10,20,30,40,50]
# def add_five(num):
#     return num+5
# result=map(add_five,number)
# print(list(result))
# output:
# [15, 25, 35, 45, 55]

# map using add 5
# number=[10,20,30,40,50]
# result=list(map(lambda x:x+5,number))
# print(result)
# output:[15, 25, 35, 45, 55]


# map using upper case
# names=["mahi","hari","priya"]
# def uppercase(name):
#     return name.upper()
# result=map(uppercase,names)
# print(list(result))
# output:
# ['MAHI', 'HARI', 'PRIYA']

#filter function
# number=[0,20,30,40,50]
# def check(num):
#     return num>25
# result=filter(check,number)
# print(list(result))
# output:
# [30, 40, 50]


#filter  using 40 plux number
# number=[35,80,70,23,86,24,30,97]
# def pss(num):
#     return num>40
# result=filter(pss,number)
# print(list(result))
# output:
# [80, 70, 86, 97]


#even number
# number=[10,20,30,40,50]
# def even(num):
#     if num%2==0:
#         return num
# result=filter(even,number)
# print(list(result))
# output:
# [10, 20, 30, 40, 50]


#zip function
# names=["rahul","arun","priya"]
# marks=[85,97,98]
# result=list(zip(names,marks))
# print(result)
# output:
# [('rahul', 85), ('arun', 97), ('priya', 98)]


#zip add age
# names=["rahul","arun","priya"]
# marks=[85,97,98]
# ages=(20,24,25)
# for name,age,mark in zip(names,ages,marks):
#     print(name,age,marks)
# output:
# rahul 20 (85, 97, 98)
# arun 24 (85, 97, 98)
# priya 25 (85, 97, 98)



#variable scope
# x=100
# def display():
#     y=200
#     print(x)
#     print(y)
# display()
# print(x)
# output:
# 100
# 200
# 100

#model
# calcultor.py lo file
# def add(a,b):
#     return a+b 
# def sub(a,b):
#     return a-b
# def multi(a,b):
#     return a*b
# main.py lo file
# import calculator
# print(calculator.add(10,20))
# print(calculator.sub(20,30))
# print(calculator.multi(5,3))
# output:python main.py
# 30
# -10
# 15


#package
#A2B4C6 code
# s = "A2B4C6"
# out = ""
# for i in range(0, len(s), 2):
#     ch = s[i]
#     n = int(s[i+1])
#     for j in range(n):
#         if j % 2 == 0:
#             out += ch.upper()
#         else:
#             out += ch.lower()
# print(out)
# output:
# AaBbBbCcCcCc

#string 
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
# output: aAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAazZzZzZz
# hHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHh
# HhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHhHh
# HhHhHhHhHhHhHhHhHhHhHhHhHhH



