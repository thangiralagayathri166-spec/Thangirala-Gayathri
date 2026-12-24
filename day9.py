#file handling
# file=open("student.txt","w")
# file.write("name:gayathri\n")
# file.write("age:21\n")
# file.write("course:python\n")
# file.close()
# print("Data save successfully")
# output:
# Data save successfully


#read function
# file = open("student.txt","r")
# data =file.read()
# print(data)
# file.close()
# output:
# name:gayathri
# age:21
# course:python


#readlines
# file = open("student.txt","r")
# data =file.readlines()
# data =file.readline()
# data =file.read()
# print(data)
# file.close()
# output:
# [name:gayathri
# age:21
# course:python
# city:bengalore]


#update function
# file=open("student.txt","a")
# file.write("city:bengalore\n")
# file.close()
# print("new data added")
# output:
# new data added
# name:gayathri
# age:21
# course:python
# city:bengalore


#file handling 
# with open("student.txt","r") as file:
#     data=file.read()
#     print(data)
# output:
# name:gayathri
# age:21
# course:python
# city:bengalore

# import csv
# student =[
#     ["name","age","marks"],
#     ["rahul",21,85],
#     ["priya",22,90],
#     ["shiva",20,70]
# ]
# with open("student.csv","w",newline="") as file:
#     write =csv.writer(file)
#     write.writerows(student)
# print("CSV file created")
# output:
# CSV file created

# import csv
# with open("student.csv","r") as file:
#     reader=csv.reader(file)
#     for row in reader:
#        print(row)
# output:
# ['name', 'age', 'marks']
# ['rahul', '21', '85']
# ['priya', '22', '90']
# ['shiva', '20', '70']

# a=10
# b=2
# c=a/b
# print(c)



# try:
#     a=int(input("enter first number:"))
#     b=int(input("enter second number:"))
#     result=a/b
#     print("result:",result)
# except ZeroDividerError:
#     print("Cannot divide by zero")
# except ValueError:
#     print("please enter number only")
# finally:
#     print("program execution completed")
# output:
# enter first number:20
# enter seond number:30
# result: 0.6666666666666666
# program execution completed

# age=int(input("enter your age"))
# if age<18:
#     raise ValueError("age must be 18 or above")
# else:
#     print("you are eligible")
# output:
# enter your age20
# you are eligible



# try:
#     age=int(input("enter the age:"))
#     if age<18:
#         raise ValueError("age must be 18 or above")
#     else:
#         print("you are eligible")
# except  ValueError:
#     print("error",e)
# output:
# enter the age:20
# you are eligible

#json dumps
# import json
# student={
#     "name":"gayathri",
#     "age":21,
#     "course":"python"
# }
# data=json.dumps(student)
# print(data)
# output:
# {"name": "gayathri", "age": 21, "course": "python"}


#json load
# import json
# data='{"name":"gayathri","age":21,"course":"python"}'
# student=json.loads(data)
# print(student["name"])
# output:
# gayathri


# import math  
# print(math.sqrt(25))
# print(math.factorial(5))
# print(math.ceil(4.2))
# print(math.floor(4.8))
# print(math.pi)
# output:
# 5.0
# 120
# 5
# 4
# 3.141592653589793


#random library
# import random
# number =random.randint(1, 100)
# print("random number:",number)
# output:
# random number: 60


#2 numbers using random number
# import random
# number1=random.randint(1, 100)
# number2=random.randint(1, 100)
# print("random number:",number1)
# print("random number:",number2)
# output:
# random number: 92
# random number: 48



#print names using random
# import random
# lst=["mahi","hari","priya","anu"]
# name=random.choice(lst)
# print(name)
# output:
# priya



#rock paper scissors
# import random
# options=["Rock","paper","scissors"]
# computer=random.choice(options)
# user=input("choose rock,paper or scissors:").lower()
# print("computer choose:",computer)
# print("you choose:",user)
# if user==computer:
#     print("its a tie!")
# elif user=="rock" and computer=="scissors":
#     print("you win!")
# elif user=="paper" and computer=="rock":
#     print("you won!")
# elif user=="scissors" and computer=="paper":
#     print("you win!")
# elif user in options:
#     print("computer wins!")
# else:
#     print("Invalid choice!")
# output:
# choose rock,paper or scissors:paper
# computer choose: scissors
# you choose: paper
# computer wins!


#date and time
# import datetime
# today=datetime.date.today()
# now=datetime.datetime.now()
# print("current date and time:",now)
# print("Today's date:",today)
# output:
# current date and time: 2026-12-23 15:41:14.260529
# Today's date: 2026-12-23


#datetime reverse
# import datetime
# today=datetime.date.today()
# now=datetime.datetime.now()
# print("current date and time:",now)
# print("Today's date:",today.strftime("%d-%m-%y"))
# output:
# current date and time: 2026-12-23 15:50:41.678133
# Today's date: 23-12-26






