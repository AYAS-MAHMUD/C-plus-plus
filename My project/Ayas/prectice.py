# rows = input("Enter the value : ")
# rows = int(rows)

# for j in range(1,rows+1):
#     print("* " *j)

'''name = input("Enter your name : ")
print("my name is : ",name)'''
# x=5
# y=2
# z=8
# print(x,y,z,sep="-")
# x=1+3j
# c = "A"
# print(ord(c)) #character to ascii..

# ac=66
# print(chr(ac)) #ascii to character..
# n1=input("Enter n1 : ")
# n2=input("Enter n2 : ")
# n1= int(n1)
# n2= int(n2)
# sum=n1+n2
# print("The result is : ",sum)

# x=["banana","apple","cherry"] #list.......
# print("apple is present : ","apple" in x)
# print("apple is present : ","mango"  not in x)

# radius = float(input("Enter your radius : "))
# x= 3.1416 * radius * radius
# print("The result is : ",x)

# a=int(input("Enter the number a : "))
# b=int(input("Enter the number b : "))
# print("a rased to the power b : ",a**b)

# convert celcius to fahrenheit

# celcius = int(input("Enter your celsius : "))

# ft =(celcius*9/5)+32
# print("The fahrenheit is : ",ft)


# import datetime
# now= datetime.datetime.now()

# print("Current date and time : ")
# print(now.strftime("%y-%m-%d...%H:%M:%S"))

'''List'''
#append
#lists=[34,54,23,65,87,34]
#lists.append(99)
#print(lists) ans=>.............99

# extend
# ll=[23,4,56,77,34,54,22]
# mm=[98,99]
# ll.extend(mm)
# print(ll)

#insert
# lists=[34,56,32,33,45]
# lists.insert(2,99)
# print(lists) ans=>[34, 56, 99, 32, 33, 45]

# ll=["hello","apple","orange","banana"]
# ll.pop(1)  ........pop deye index
# print(ll)


# ll=[23,543,56,776,34]........remove deye value
# ll.remove(23)
# print(ll)

# lists=[53,55,67,33,11,22,11,22,44]
# new_list=[i for i in lists if i>30] #this called list comprehension
# print(new_list)

# import random
# lower = "abcdefghijklmnopqrstuvwxyz"
# upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# numbers ="0123456789"
# symbols = "[]{}()*;/,._-"
# all = lower + upper + numbers + symbols
# length = 16
# password = "".join(random.sample(all,length))
# print(password)
    
#     import platform
# print(platform.python_version())
# import calendar
# print(calendar.calendar(2020))
# for row in range(6):
#     for col in range(7):
#         if (row==0 and col%3!=0) or (row==1 and col%3==0) or (row-col==2) or (row+col==8):
#             print("S ",end="")
#         else:
#             print(" ",end=" ")
#     print()

# from random import *
# user_password = input("Enter your password: ")
# password = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','1','2','3','4','5','6','7','8','9','0']
# guess = ""
# while (guess != user_password):
#     guess = ""
#     for letter in range (len(user_password)):
#         guess_letter = password[randint(0,61)]
#         guess = str(guess_letter) + str(guess)
#         print(guess)

# print("Your password is:",guess)


