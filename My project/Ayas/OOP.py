# #create class
# class student:
#     #__init__ is a constractor
#     def __init__(self,name,id,) -> None:
#         self.name=name
#         self.id=id
#     #def ayas is a object mattod
#     def ayas(self):
#         print("Name: ",self.name,"\n","ID: ",self.id)

# #create object
# s1=student("ayas",33)
# s2=student("riax",55)

# #funtion call
# s1.ayas()
# s1.id=99
# s2.ayas()
# s1.ayas()
# #print("Name: ",s1.name,"\n","ID: ",s1.id)

# class home:
#     def __init__(self) -> None:
#         self.window=4
#         self.door=2

#     def view(self):
#         print(self.window,"windows",self.door,"doors")

# '''==========================================================='''
# h1=home()
# h2=home()
# h1.window=6
# h1.view()
# h2.door=4
# h2.view()

# class car:
#     def __init__(self,name,model):
#         self.name=name   #instance variable
#         self.model=model #instance variable
#         self.wheel=4     #instance variable
#     def view(self):
#         print("The model :",self.name,"is",self.model)
#         print("It is a",self.wheel,"wheel car")
# #=============================================
# c1=car("BMW",2016)
# c2=car("Audi",2020)

# c1.view()
# c2.view()

# class person:
#     def __init__(self,name) -> None:
#         self.name=name
#     def say_hello(self):
#         print("Hello {}........".format(self.name))
#         print("How are you?")
#         print("and do you have any girlfriend","\n","If you have girlfriend. Sothe her name is what.?")

# n=input("Enter the name :")

# a=person(n)
# a.say_hello()  

# class calculator:
#     def product(self,*nums):
#         sum=1
#         for x in nums:
#             sum*=x
#         print(sum)

# c=calculator()
# c.product(4,5)

# class cat:
#     def __init__(self) -> None:
#        pass
#     def view(self,num,clr):
#         num=num+5
#         clr1=clr
#         clr[0]="Green"
#         print("Methood inside:",num)
#         print("methood inside:",clr1)

# c1=cat()
# colors=["Black","Red","Yello","Blue"]
# x=55
# print("methood outside:",x)
# print("methood outside:",colors)

# c1.view(x,colors)

# class house:
#     def __init__(self,w,d) -> None:
#         self.window = w
#         self.door = d
#     def view(self):
#         print("The house has",self.window,"window and",self.door,"door")
#     def __add__(self,other):
#         new_window = self.window + other.window
#         new_door = self.door + other.door
#         obj =house(new_window,new_door)
#         return obj

# h1=house(6,3)
# h2=house(8,2)
# h1.view()
# h2.view()
# h3=h1+h2
# h3.view()

