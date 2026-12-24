# n = 5

# for i in range(1, 2*n):
#     r = i if i <= n else 2*n-i

#     for j in range(1, r+1):
#         print(2*j, end=" ")

#     for j in range(2*(n-r)):
#         print("", end=" ")

#     for j in range(r, 0, -1):
#         print(2*j-1, end=" ")

#     print()






#sliding  window
# number=[2,4,6,8,10,12,14]
# k=3
# for i in range(len(number)-k+1):
#     total=0
#     for j in range(i,i+k):
#         total+=number[j]
#     print(total)
# output:
# 12
# 18
# 24
# 30
# 36


#sliding window add using sciling
# number=[2,4,6,8,10,12,14]
# k=3
# window_sum=sum(number[:k])
# print(window_sum)
# for i in range(k,lrn(number)):
#     window_sum=window_sum -number[i-k]+number[i]
# print(window_sum)
# output:
# 12
# 18
# 24
# 30
# 36


#hash function
# class Hashmap:
#     def_init_(self):
#         self.table=[[] for_in range(self.size)]
#     def hash_function(self,key):
#         return hash(key) % self.size
#insert the key
    # def insert(self,key,value):
    #     index=self.hash_function(key)
    #     for pair in self.table(index):
    #         if pair[0]==key:
    #             pair[1]=value
    #             return
    #     self.table[index].append([key,value])
    #     print("key deleted")
    #     return
    # self.table(index).append([key,value])
#search of key
    # def search(self,key):
#         index=self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0]==key
#                 return pair[i]
#             return "key is not found"
# #delete 
#     def delete(self,key):
#         index=self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0]==key:
#                 self.table[index].remove(pair)
#                 print("key deleted")
#                 return
#         print("key not found")
# #display
#     def display(self):
#         for bucket in self.table:
#             for pair in bucket:
#                 print(pair[0],":",pair[1])
# h=Hashmap()
#insert
# h.insert("name","gayathri")
# h.insert("age",20)
# h.insert("city",nrt)
# #search
# print("hash map:")
# h.display()
# print("search",h.search("name"))
# #update
# h.insert("age",21)
# print("update age",h.search("age"))
# #delete
# h.delete("city")
# print("after deletion")
# h.display()


#debug codes
# s="python"
# reverse=""
# for i in range(len(s)):
#     reverse=s[::-1]
# print(reverse)
# output:


# for i in range(1,10):
#     if i %2==0:
#         print(i)

# number=[10,20,30,40,50]
# largest=0
# for num in number:
#     if num > largest:
#         largest=num
# print(largest)


# s="programming"
# count=0
# for ch in s:
#     if ch in "aeiou":
#         count+=1
#         print(count)

# s="madam"
# if s==s[::-1]
#     print("not a palindrome")
# else:
#     print("is a palindrome")

# number=[10,20,30,40]
# largest=number[0]
# second=number[0]
# for num in  number:
#     if num>largest:
#         second=largest
#     elif  num!=largest and num>second:
#         second=num
# print(second)


# correct codes
# number=[10,20,30,40]
# largest=number[0]
# second=number[0]
# for num in  number:
#     if num>largest:
#         second=largest
#     elif  num!=largest and num>second:
#         second=num
# print(second)

#econd largest
# number=[10,20,30,50,60]
# second_largest=lambda num:sorted(set(num))[-2]
# print(second_largest(number))
# output:50


#fibonacci series in while loop using
# n=int(input("Enter the number:"))
# a=0
# b=1
# count=0
# while count<n:
#     print(a, end=" ")
#     c=a+b 
#     a=b 
#     b=c
#     count+=1
# output:
# Enter the number:8
# 0 1 1 2 3 5 8 13 



#recursion
# def print_number(n):
#     if n==6:
#         return
#     print(n)
#     print_number(n+1)
# print_numbe(1)
# output:1
# 2
# 3
# 4
# 5

#reverse recursion
# def print_number(n):
#     if n==0:
#         return
#     print(n)
#     print_number(n-1)
# print_number(5)
# output:
# 5
# 4
# 3
# 2
# 1

# number=[0,1,0,3,12]
# position=0
# for i in range(len(number)):
#     if number[i]!=0:
#         number[position]=number[i]
#         position+=1
# while position <len(number):
#             number[position]=0
#             position+=1
# print(number)
# output:
# [1, 3, 12, 0, 0]


#voting alg
# number=[2,2,1,1,1,2,2]
# frequency={}
# for num in number:
#     if num in frequency:
#         frequency[num] +=1
#     else:
#         frequency[num] =1
# for num in frequency:
#     if frequency[num]>len(number)//2:
#         print("Majority element:",num)
#         break
# output:
# Majority element: 2

#intersection
# a={1,2,2,1}
# b={2,2}
# result=a.intersection(b)
# print(result)
#        or
# num1=[1,2,2,1]
# num2=[2,2]
# result=[]
# for num in num2:
#     if num in num2 and num not in result:
#        result.append(num)
# print(result)
# ouput:
# [2]

# s=int(input("enter the string:"))
# k=3
# for i in range(len(s)-k+1):
#     total=0
#     for j in range(i,i+k):
#         total+=s[j]
#     print(total)



s="abcabcbb"
seen=set()
left=0
maximum=0
for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left+=1
    seen.add(s[right])
    current_length=right-left+1
    maximun=max(maximum, current_length)
print("longest substring length",maximum)