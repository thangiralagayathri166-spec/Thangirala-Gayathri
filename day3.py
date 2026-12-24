# i=1
# while i<=5:
#     print("Hii Gayathri")
#     i=i+1


# i=1
# while i<=10:
#     print(i)
#     i+=1



# for i in range(1,6):
#     print(""*(4-i)+"*"*i)
# for i in range(4,0,-1):
#     print(""*(3-i)+"*"*i)



# for i in range(1,6):
#     print(""*(4-i)+"*"*i)



# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print(k,end=" ")
#     print()

# for i in range(1,6):
#     print(""*(4-i)+"*"*i)

# n=5
# for i in range(1,6):
#     print(""*(4-i)+"*"*i)
# for i in range(1,6):
    
# av=5
# x=int(input("How many canday you want:"))
# i=1
# while i<=5:
#     if i>av:
#         break
#         print("candy")
#     i+=1
#     print("bye")



# for i in range(1,10):
#     if i%3==0 or i%5==0:
#         continue
#     print(i)

#string function
# name='gayathri'
# college='Tec'
# city='nrt'
# print(name)
# print(college)
# print(city)

#index
# name='gayathri'
# college='Tec'
# city='nrt'
# print(name[1])


# name='gayathri'
# college='Tec'
# city='nrt'
# print(name[-8])

#string sciling
# name="Tirumala Engineering College"
# print(name[-4]) 
# print(name[1:4]) 
# print(name[2:5]) 

#mutable
# name="gayathri"
# name(1)="B"
# new_name="B"+name[1]
# print(new_name)

#upper case
# name="gayathri"
# print(name.upper())

#lower case
# name="GAYATHRI"
# print(name.lower())


#strip function
# name="    python    is a candy"
# print(name.strip())


#replace function
# message="python"
# new_message=message.replace("python","java")
# print(new_message)


#split
# message="python is language"
# lis=message=message.split()
# print(lis)


#join
# lis=['m','a','h','a']
# str="".join(lis)
# print(str)



#formate string
# name="gayathri"
# age=27
# print(f"my name is {name}")
# print("I am (age) years old")


#character traversal
# world="sairam"
# for ch in world:
#     print(ch)
# output:
# s
# a
# i
# r
# a
# m

#vowels
# world="education"
# count=0
# for ch in world:
#     if ch in "aeiou":
#         count=count+1
# print("total vowels:",count)
# output:
# total consonants: 5


#consonants
# world="education"
# count=0
# for ch in world:
#     if ch not in "aeiou":
#         count=count+1
# print("total consonants:",count)
# output:
# total consonants: 4


#reverse number
# world="gayathri"
# reverse=""
# for ch in world:
#     reverse=ch+reverse
# print(reverse)
# output:irhtayag


#palindrome number
# world="151"
# palindrome=""
# for ch in world:
#     palindrome=ch+palindrome
# print(palindrome)


#palindrome or not
# world=input("Enter the name:")
# reverse=world[::-1]
# if  world==reverse:
#     print("palindrome")
# else:
#     print("not a palindrome")
# output:
# Enter the name:madam
# palindrome


#repeated world count or not repeated count
# word="gayathri"
# for ch in word:
#     if word.count(ch)==1:
#         print("first non repeating  char:",ch)
#         break
# output:
# first non repeating  char: g



#count
# word="gayathri"
# for ch in word:
#     print(ch,"appears",word.count(ch),"times")

#word count
# word="gayathri"
# for ch in word:
#    print(ch,word.count(ch),"times")


#repeated all
# word="gayathri"
# for ch in word:
#     if word.count(ch)==1:
#         print("first non repeating  char:",ch)
#         break


#list reverse
# lis=['h','e','l','l','o']
# reverse=lis[::-1]
# print(reverse)
# output:
# ['o', 'l', 'l', 'e', 'h']



# for i in range(6,0,-1):
#     for i in range(1,i+1):
#         print(i,end=" ")
#     print()




#revere alphabets
# for i in range(6,0,-1):
#     for j in range(1,i+1):
#         print(chr(64+j),end=" ")
#     print()




# name="python  python  python  python"
# print(name=upper())


#python name
# for i in range(4):
#     for i in range(4):
#         print("PYTHON",end=" ")
#     print()

#python square
for i in range(4):
    for i in range(5):
        print("python python python python python",end=" ")