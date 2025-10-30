# zero division error
# x = int(input("enter first number"))
# y = int(input("enter the second number"))
#
# try:
#     print(x/y)
#
# except:
#        print("zero division error found")

# type error
# a = 10
# b = "nameer"
#
# try:
#     print(a + b)
# except:
#     print("type error found")

# index error
# list1 = [1, 2, 3, 4, 5]
#
# try:
#     print(list1[0])
#     print(list1[1])
#     print(list1[5])
# except:
#     print("index error found")


# def display(x):
#     if x < 7:
#         y = x / (x - 6)
#         print(y)
#
#
# try:
#     display(2)
#     display(6)
# except ZeroDivisionError:
#     print("zero division error")


# def add(x):
#     try:
#         a = 5 / x
#     except ZeroDivisionError:
#         print("zero division error")
#     else:
#         print(a)
#     finally:
#         print("process finished")
# add(0

list1 = [1, 2, 3, 4, 5]
try:
    index_number = int(input("enter the index number: "))
    index_value = list1[index_number]
except IndexError:
    print("index error")
else:
    print(f"index number: {index_value}")
finally:
    print("process finished")





