#mutable list
# numbers=[10,20,30,40]
# numbers[0]=100
# print(numbers)
# output:
# [100, 20, 30, 40]

#immutable tuple
# numbers=(10,20,30,40)
# numbers[0]=100
# print(numbers)
# output:
# cannot tuple


#mutable list
# alp=["A","B","C","D"]
# print(alp)
# output:
# ['A', 'B', 'C', 'D']

#tuple
# a=10
# print(type(a))
# output:
# <class 'int'>

#indexing
# name=("arun","banu","maha")
# print(name[0])
# print(name[1])
# output:
# arun
# banu


#sciling
# name=("arun","banu","maha")
# print(name[0])
# print(name[1:1])
# output:
# arun
# ('banu', 'maha')


#repeation
# a=(10,20)
# print(a*3)
# output:
# (10, 20, 10, 20, 10, 20)


#concentation
# a=(10,20,30,40)
# b=(50,60,70,10)
# result=a+b
# print(result)
# output:
# (10, 20, 30, 40, 50, 60, 70, 10)

#line by line
# names=("banu","arun","maha")
# for name in names:
#     print(name)
# output:
# banu
# arun
# maha

#searching number
# number=(10,20,30,40)
# print(20 in number)
# print(100 in number)
# output:
# True
# False



#tuple visiting
# number=[10,20,30,40]
# print(20 in number)
# print(100 in number)
# output:
# True
# false

#sets
# students={"rahul","arun","priya","rahul","priya"}
# print(students)
# output:
# {'priya', 'arun', 'rahul'}

#sets lo add
# number={10,20,30}
# number.add(40)
# print(number)
# output:
# {40, 10, 20, 30}

#sets
# a=()
# b=set()
# print(type(a))
# print(type(b))
# output:
# <class 'tuple'>
# <class 'set'>


#union operation in sets
# a={10,20,30,40}
# b={50,60,30,40}
# result=a.union(b)
# print(result)          or     //print(a/b)
# output:
# {40, 10, 50, 20, 60, 30}


#intersection in sets
# a={10,20,30,40}
# b={50,60,30,40}
# result=a.intersection(b)     
# print(result)        or //print(a&b)
# # output:
# {40,30}

#diffference
# a={10,20,30,40}
# b={50,60,30,40}
# result=a.difference(b)
# print(result)
# output:
# {10, 20}

#dictionary key
# student={
#     "name":"gayathri",
#     "age":21,
    # "course":"python",
#     "marks":99
# }
# print(student.keys())   
# print(student.values())
# print(student.items())
# output:
# dict_keys(['name', 'age', 'course', 'marks'])
# dict_values(['gayathri', 21, 'python', 99])
# dict_items([('name', 'gayathri'), 
# ('age', 21), ('course', 'python'), ('marks', 99)])


#dictionary in loop
# student={
    # "name":"rahul",
    # "age":21,
#     "marks":98
# }
# for key in student.keys():
#     print(key)
# output:
# name
# age
# marks


#values,key,items
# student={
#     "name":"rahul",
#     "age":21,
#     "marks":98
# }
# for key,values in student.items():
#     print(key,":",values)
# output:
# name : rahul
# age : 21
# marks : 98



#adding new one
# student={
#     "name":"gayathri",
#     "age":21,
#     "marks":98
# }
# student["course"]="java"
# print(student)
# output:
# {'name': 'gayathri', 'age': 21, 'marks': 98, 'course': 'java'}


#delete or pop age
# student={
#     "name":"gayathri",
#     "age":21,
#     "marks":98
# }
# student.pop("age")
# print(student)
# output:
# {'name': 'gayathri', 'marks': 98}


#clear all
# student={
#     "name":"gayathri",
#     "age":21,
#     "marks":98
# }
# student.clear()
# print(student)
# output:{}


#squares numbers
# number=[1,2,3,4,5]
# squares={num: num * num for num in number}
# print(squares)
# output:
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

#prime number in dict
# prime_numbers={}
# for num in range(2,21):
#     count=0
#     for i in range(1,num+1):
#         if num %i==0:
#             count+=1
#     if  count==2:
#         prime_numbers[num]="prime"
# print(prime_numbers)
# output:
# {2: 'prime', 3: 'prime', 5: 'prime', 7: 'prime', 11: 'prime', 
# 13: 'prime', 17: 'prime', 19: 'prime'}


#nested dict
# student={
    # "student1":{
    #     "name":"gayathri",
    #     "age":21,
    #     "marks":95
    # },
    # "student2":{
    #     "name":"ani",
    #     "age":32,
    #     "marks":98
    # },
    # "student3":{
    #     "name":"mahi",
    #     "age":26,
    #     "marks":97
#     },
#     "student4":{
#         "name":"anu",
#         "age":46,
#         "marks":99
#     }
# }
# print(student["student1"]["marks"])
# student["student1"]["marks"]=95
# student["student5"]:{
#     "name":"kiran",
#     "age:22"
#     "marks":35
# }



#letters count
# sentence="python is easy and python is powerful"
# words=sentence.split()
# frequency={}
# for read in words:
#     if read in frequency:
#         frequency[read]+=1
#     else:
#         frequency[read]=1
# print(frequency)
# output:
# {'python': 2, 'is': 2, 'easy': 1, 'and': 1, 'powerful': 1}

#unique set
# number=[10,20,30,10,20,30,50]
# unique=set(number)
# print(unique)
# output:
# {10, 20, 50, 30}




# for i in range(1,6):
#     print(" "*(5-i)*2+"A"*(2*i-1))
# for i in range(3):
#     print("    A")



#home of A
# for i in range(1, 6):
#     print(" " * (5 - i) * 2 + "A " * (2 * i - 1))

# for i in range(3):
#     print("    A" + " " * 7 + "A")

# print("A " * 9)
# output:
#         A
#       A A A 
#     A A A A A 
#   A A A A A A A 
# A A A A A A A A A 
#     A       A
#     A       A
#     A       A
# A A A A A A A A A 


# for i in range(1, 6):
#     print(" " * (5 - i) * 2 + "A " * (2 * i - 1))
# for i in range(3):
#     print("    A" + " " * 7 + "A")

# print("A " * 9)


# for i in range(1,6):
#     if i==1 or i==5:
#         print("G G G G G")
#     else:
#         print("G     G")
        
    
# for i in range(1,6):

#     if i==1 or i==5:
#         print("G G G G G")
# for i in range(4):
#         print()       
#     else:
#         print("G       G")



# for i in range(1,7):

#     if i==1:
#         print("G G G G G G")
#         print("G")
#         print("G")
#         print("G     G G G")
#         print("G     G   G")
#         print("G G G G   G")
#         print("          G")
# OUTPUT:
# G G G G G G
# G
# G
# G     G G G
# G     G   G
# G G G G   G
#           G



# for i in range(6):
#     if i==1:
#     print("G")