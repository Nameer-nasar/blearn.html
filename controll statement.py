# age = 22
# if age > 18:
#     print("eligible to vote")
# elif age == 18:
#     print("eligible")
# else:
#     print("not eligible")

# if the "if" condition is true it will take the if condition and will not go to the next condition and loop ends there.
# if the "if" is not true it will take "elif condition" and then the loop ends there.
# if none of the condition is true it will take the "else" condition and loop ends.

# indentation error: put space after a condition is established, otherwise use "tab" key to make indentation.


# n =  int(input("enter the number of fib series: "))
# a,b = 0,1
# count = 0

# while count < n:
#     print(a,end=" ")
#     a,b = b, a+b
#     count +=1


# for loop

# text = "python"

# for i in text:
#     print(i, end=" ")


# full_name = ["my","name","is","nameer"]

# for i in full_name:
#     print(i)


# for i in range(1,6):
#     print(f"{i} square is {i**2}")

# nested for loop

# for i in range(1,4):
#     for j in range(1,3):
#         print(i,j)


# a=[1,2,3]
# b=["a", "b", "c"]

# for i in a:
#     for j in b:
#         print(i,j)


# total = 0
# for i in range(1,11):
#     total +=i
# print(f"sum is {total}")    

# for i in range(10,0,-1):
#     print(i, end=" ")
# print("go!!!")    

# numbers = [4,5,6,7]
# total = 0

# for i in numbers:
#     total += i
# print(total)    


# text = "i love programming"
# vowels = "aeiouAEIOU"
# count = 0
# found = ""
# for i in text:
#     if i in vowels:
#         count+=1
#         found+= i
# print(f"number of vowels: {count} and vowels found:{found}")        

# for i in range(1,51):
#     if i%5 == 0:
#         print(i,end="")

# list_1=[1,2,3,4,5]
# list_2=[3,4,5,6]

# for i in list_1:
#     if i in list_2:
#         print(i,end=" ")


# text = "i love programming"
# vowels = "aeiouAEIOU"
# count = 0
# found = []
# for i in text:
#     if i in vowels:
#         count+=1
#         found.append(i)
# print(f"number of vowels: {count} and vowels found:{found}")   

# num=(1,2,3,4,5)
# squares = []
# for i in num:
#     squares.append(i**2)
# print(squares)

# list_1=[1,2,3,4,5]
# list_2=[3,4,5,6]
# duplicate = []

# for i in list_1:
#      if i in list_2:
#         duplicate.append(i)
# print(f"duplicate occured: {duplicate}") 

# a,b =0,1
# for i in range(1,11):
#     print(a,end=" ")
#     a,b = b,a+b

# for i in range(1,20):
#         if i == 16:
#             break
#         else:
#             print(i,end=" ")


# for num in range(2,21):
#     count=0
#     for i in range(1,num+1):
#         if num % i==0:
#             count+=1
#     if count==2:
#            print(num,end=" ")     


# total = 0
# n = int(input("how many expenses to enter? "))
# for i in range(n):
#     expense= float(input(f"enter expenses {i+1}: " ))
#     total += expense
# print("total expenses:",total)    

# shopping_list=[]
# n = int(input('enter the number of items you need to add: '))
# for i in range(n):
#     item = input(f"enter the item {i+1}: ")
#     shopping_list.append(item)
# print("your shopping list is:")
# for items in shopping_list:
#     print(items)

# text = "helloo"
# checked = ""

# for i in text:
#     if i not in checked:
#         count = 0
#         for c in text:
#             if c == i:
#                 count+=1
#         print(i,":", count)
#         checked+=i            

# my_list = [1,2,3,4]
# my_list.clear()
# print(my_list)

# my_list=[1,2,3,4]
# print(my_list.index(4))

# my_list=[1,2,3,4,5,4,4]
# print(my_list.count(4))

# my_list=[0,0.1,0.2,3,7,5,2,2.9,3,5]
# my_list.sort()
# print(my_list)

# my_list=[0,0.1,0.2,3,7,5,2,2.9,3,5]
# my_list.sort(reverse=True)
# print(my_list)

# my_list=[5,2,100,11,1.8]
# my_list.reverse()
# print(my_list)

# my_list=[1,3,5,7]
# new_list=my_list.copy()
# print(new_list)

# my_list=[1,2,3,4]
# print(max(my_list))

# my_list=[1,2,3,4]
# print(min (my_list))

# print(list(range(1,11)))

# my_list=["a","b","c","d"]
# for x,y in enumerate(my_list):
#     print(x, y)

# my_list=[1,2,3]
# your_list=["a","b",'c']
# print(list(zip(my_list,your_list)))

# names=["nameer","najiya","ansila"]
# number=[1,2,3]
# for x,y in zip(names,number):
#     print(x,y)

# list comprehension
# my_list=[1,2,3,4,5]
# new_list=[x for x in my_list if x!=4]
# print(new_list)

# my_list=[1,2,3,4,5]
# new_list=[]
# for i in my_list:
#     if i!=4:
#         new_list.append(i)
# print(new_list)        

# my_tuple=(1,2,3,4)
# print(my_tuple[3])

# my_tuple=(1,2,3,4)
# print(my_tuple[-4])

# my_tuple=(1,2,3,4,5,6,7,8)
# print(my_tuple[1:4:2])

# my_tuple=(1,2,3,4,1)
# print(my_tuple.count(1))

# tuple unpacking

# my_tuple=(1,2,3,4)
# a,b,c,d = my_tuple
# print(a,b,c,d)

# functions

# def my_fun():
#     print("print the function")

# my_fun()    

# def greet_user(name):
#     print('hello',name)
# greet_user("nameer")    

# def greet(name,age):
#     print("hello i am",name, "my age is",age)

# greet(26,"nameer")   
# greet(name="nameer", age=26) 

# def sum(a,b):
#     print("sum:",a+b)
# sum(10,5) 

# def multiply(x,y):
#     return x*y
# res=multiply(10,2)
# print(res)

# def greet(name="nameer"):
#     print('hello', name)
# greet()
# greet('messi')    

# def square(num):
#     return num*num
# print(square(10))
