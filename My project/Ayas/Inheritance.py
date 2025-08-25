'''Single Inheritance'''

# class parentclass:
#     def method1(self):
#         print("This method is in parentclass")
#     def method2(self):
#         print("this method2 is in parentclass")
# class childclass(parentclass):
#     def method3(self):
#         print("This method3 is in childclass....")

# s1=childclass()
# s1.method1()
# s1.method2()
# s1.method3()

''' Multilevel Inheritance'''
# class parentclass:  # parent / Base class
#     def method1(self):
#         print("This method is in parentclass")

# class childclass1(parentclass):   #ChildClass 1
#     def method2(self):
#         print("this method2 is in childclass")

# class childclass2(childclass1): #Childclass 2
#     def method3(self):
#         print("This method3 is in childclass2....")

# s1=childclass2() #object of childclass2........
# s1.method1()
# s1.method2()
# s1.method3()

'''Hierarchical inheritance'''
# class parentclass:  # parent / Base class
#     def method1(self):
#         print("This method is in parent class")
# class childclass(parentclass):
#     def method2(self):
#         print("this method2 is in child")
# class childclass2(parentclass):
#     def method3(self):
#         print("this mehtod3 is in child 2 ")

# c1= childclass()
# c2=childclass2()
# c1.method1()
# c2.method1()

'''Multiple inheritance'''
# class parentclass1:  # parent / Base class
#     def method1(self):
#         print("This method is in parent class")
# class parentclass2:
#     def method2(self):
#         print("this mehtod2 is in parentclass2")
# class childclass(parentclass1,parentclass2):
#     def method3(self):
#         print("this method 3 is in childclass")

# c1=childclass()
# c1.method1()
# c1.method2()
# c1.method3()

'''Hybrid inheritance'''
# class parentclass:  # parent / Base class
#     def method1(self):
#         print("This method is in parent class")

# class childclass1(parentclass):
#     def method2(self):
#         print("this mehtod2 is in childclass 1")

# class childclass2(childclass1):
#     def method3(self):
#         print("this mehtod3 is in childclass 2")       

# class childclass3(childclass1):
#     def method3(self):
#         print("this method 3 is in childclass")

# c1=childclass3()
# c1.method1()
# c1.method2()
# c1.method3()

'''Super()'''
# class parentclass:
#     def feature1(self):
#         print("feature1 is from parentclass")
#     def feature2(self):
#         print("feature2 is from parentclass")

# class childclass(parentclass):
#     def feature3(self):
#         super().feature1()
#         print("feature3 is from childclass")
#         super().feature2()

# obj = childclass()
# obj.feature3()
