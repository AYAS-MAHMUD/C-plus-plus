'''Namespaces'''
# a=4  # Global 
# def temp():
#     #b=2 #Local
#     global a
#     a=2
#     print(a)

# temp()
# print(a)

# x=100 #Global variable
# def outer():
#     #x=20 # Non Local variable---Enclosing
#     def inner():
#         #x=200 # local variable
#         print(x) #first ans->200...second ans-.20...third ans->100
#     inner()
# outer()

'''Decorators'''
'''1'''
# def decorator(func):
#     def inner():
#         func()  # existing functionality
#         print("md ayas") # add new functionality
#     return inner()
    
# def printer():
#     print("hello world")
#     print("hello world")
# decorator(printer)
'''2'''
# def decor(add):
#     def inner():
#         result=add()
#         num3=int(input("Enter third number:"))
#         result+=num3
#         return result
#     return inner

# @decor
# def add():
#     num1=int(input("Enter first number: "))
#     num2=int(input("Enter second number: "))
#     result= num1+num2
#     return result
# print(add())
'''3'''
# def decor1(func):
#     def inner():
#         return func().upper()
#     return inner

# def decor2(func):
#     def inner():
#         return func().split()
#     return inner

# def get_name():
#     name=input("Enter first name: ")
#     sirname=input("Enter sirname:")
#     full_name=name+" "+sirname
#     return full_name
# a=decor2(decor1(get_name))
# print(a())
'''4'''
# def decor(func):
#     def inner():
#         print("................")
#         func()
#         print("................")
#     return inner
# @decor
# def hello():
#     print("hello world")
# @decor
# def ayas():
#     print("ayas")

# hello()
# ayas()
'''5'''
# import time
# def timer(fun):
#     def inner(*args):
#         start=time.time()
#         fun(*args)
#         print("time taken by",fun.__name__,time.time()-start,'second')
#     return inner
# @timer
# def hello():
#     print("hello world")
#     time.sleep(2)
# @timer
# def sq(num):
#     print(num**2)
#     time.sleep(2)

# hello()
# sq(3)