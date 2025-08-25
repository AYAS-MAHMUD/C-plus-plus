'''Instance method'''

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

'''class method'''
# class employee:
#     org_name = 'MD AYAS'
#     def __init__(self,name) -> None:
#         self.name=name

#     @classmethod
#     def info(cls):
#         return cls.org_name
# print(employee.info())


'''static method'''
# class employee:
#     org_name = 'MD AYAS'
#     def __init__(self,name) -> None:
#         self.name=name

#     @staticmethod
#     def info():
#         print("hello world")

# employee.info()

'''static method'''
# class student:
#     uni_name = "Brac University at bangladesh"
#     def __init__(self,name,id) -> None:
#         self.name=name
#         self.__id=id
#     def details(self):
#         print("Name:",self.name,"\n","ID:",self.__id,"\n","University name",student.uni_name)
#     @staticmethod
#     def check_department(id):
#         if id[3:5] == "01":print("CSE")
#         elif id[3:5]=="41":print("EEE")

# s1=student("ayas",55)
# s2=student("riax",99)

# s1.details()
# s2.details()

# student.check_department("15341007")

def fun(a,b):
    result = a+b
    return result

a=int(input("Enter number :"))
b=int(input("Enter number :"))

print("the result is:",fun(a,b))