#  age=20
#  if age>=18:
#      print("you are eligible to vote")


#  marks=int(input("enter your marks"))
#  if marks>=35:
#    print("pass")


#  rainy='yes'
#  if rainy=='yes':
#    print('you take umbrella')


#  hungry='yes'
#   if hungry=='yes':
#       print('you eat food')


# #  number=int(input("Enter even number"))
# #  if  number%2==0:
# #      print("even ")
# #  else:
# #      print("odd ")


#   num1=int(input("Enter a value"))
#   num2=int(input("enter b value"))
#   if num1>num2:
#       print("a is greater")
#   else:
#      print("b is greater")


#   count=int(input("count the name"))
#  if count:
#    print("length of  count")


#   age=22
#  if age<13:
#      print("child")
#  elif age<20:
#      print("Teenager")
#   elif age<60:
#      print("adult")
#  else:
#      print("senior citizen")


#  marks=90
#  if marks>=90:
#      print("A grade")
#  elif marks>=70:
#      print("B grade")
#  elif marks>=40:
#      print("C grade")
#  else:
#      print("D grade")


#  a=10
#  b=5
#  operator="*"
#  if operator=="+":
#     print("Addition:",a+b)
#  elif operator=="-":
#      print("Sub:",a-b)
#  elif operator=="*":
#      print("multi:",a*b)
#  elif operator=="/":
#      print("division:",a/b)
#   else:   
#       print("Invalid operator")

# match case
#  choice=int(input("Enter your choice:"))
#  match choice:
#      case 1:
#          print("check balance")
#      case 2:
#          print("Withdraw money")
#      case 3:
#          print("Deposit money")
#      case 4:
#          print("exit")
#      case _:
#          print("Invalid choice")


#     #venues
# print("1.briyani")
# print("2.sweet")
# print("3.fired rice")
# choice=int(input("Enter your choice"))
# match choice:
#     case 1:
#         print("briyani")
#     case 2:
#         print("sweet")
#     case 3:
#         print("fired rice")
#     case _:
#         print("Invalid menu")


#loops
# for i in range(3):
    # print("good afternoon")


# for loop
# for i in range(1,6):
    #    print(i)


#tables
# num=int(input("Enter the number"))
# for i in range(1,11):
    # print(num,"x",i,"=",num*i)


#stars triangle
# for i in range(6,0,-1):
    # print("*"*i)

# star square
# for i in range(5):
    # print("* * * * *")

#triangle numbers
# for i in range(1,6):
    # for i in range(1,i+1):
        # print(i,end=" ")
    # print()


#triangle numbers
# for i in range(1,11):
#     for i in range(1,i+1):
#         print(i,end=" ")
#     print()


#reverse number
# for i in range(5,0,-1):
#     for i in range(1,i+1):
#         print(i,end=" ")
#     print()


# for i in range(1,5):
    # print(" "*(4-i)+"*"*i)


# for i in range(1,11):
#     print(" "*(10-i)+"*"*i)

#square box numbers
# for i in range(1,5):
#     if i==1 or i==4:
#         print("1 2 3 4")
#     else:
#         print("1     4")


# for i in range(1,5):
#     if i==1 or i==4:
#         print("* * * *")
#     else:
#         print("*     *")


#square 
# for i in range(1,6):
#     if i==1 or i==3 or i==5:
#        print("* * * * *")
       
#     else:
#        print("*   *   *")



# for i in range(1,6):
#     if i==1 or i==3 or i==5:
#         print("* * * * *")
       
#     else:
#         print("*       *")



# number=list(range(1,16))
# print("  ",end="")
# for i in range(1,6):
#     print(i,end="")
# print()
# for i in range(15,20,-1):
#     print(i,end="")
#     print(" "*10,end="")
# 


# for i in range(1,6):
#     print(""*(4-i)+"*"*i)
    


# for i in range(1,6):
# for j in range()
#     print(" "*(4-i)+"*"*i)
#     print(" "*(4-i))



# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print(k,end=" ")
#     print()




# for i in range(1,6):
#     print(""*(4-i)+"*"*i)
# for i in range(4,0,-1):
#     print(""*(3-i)+"*"*i)


# for i in range(1,6):
#     print(" "*(5-i),end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     for j in range(i-1,0,-1):
#         print(j,end=" ")
#     print()
