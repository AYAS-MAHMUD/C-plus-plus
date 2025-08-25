'''lambda funtions'''
# a=lambda x:x+20
# print(a(10))

# a=lambda a,b:a+b
# print(a(40,33))

# a=lambda a,b:(a+b,a-b,a*b,a/b)
# add,sub,mul,dev=a(50,20)
# print(add)
# print(sub)
# print(mul)
# print(dev)

'''Nested lembda'''
# add=lambda x:lambda y:x+y
# fun=add(30)
# m=fun(40)
# print(m)

'''IIFE ---Immediately Invoked Function Expressions'''
# a=(lambda x:x+1)(10)
# print(a)
# print((lambda x,y:(x+y,x-y))(20,30))
# print((lambda x:x)(10))

'''prectice '''
# a=lambda x:x[0]=="A"
# print(a("ayas"))

# a=lambda x:"Even" if x%2==0 else "Odd"
# print(a(40))

# a=lambda x:"Leap year" if x%4==0 and x%100!=0 else "Not leap year"
# print(a(2023))

# def return_sum(func,L):
#     result=0
#     for i in L:
#         if func(i):
#             result+=i
#     return result
# L=[11,14,21,23,56,78,45,29,28]
# x=lambda x:x%2==0
# y=lambda x:x%2!=0
# z=lambda x:x%3==0
# print(return_sum(x,L))
# print(return_sum(y,L))
# print(return_sum(z,L))

'''Map'''
# L=[1,2,3,4,5,6,7]
# print(list(map(lambda x:x*2,L)))
x=[1,2,3]
y=[3,4,5]
a=list(map(lambda x,y:x+y,x,y))
print(a)


'''filter'''
# L=[1,2,3,4,5,6,7]
# print(list(filter(lambda x:x>4,L)))

# numbers=[67,89,91,34,55,45,46,78]
# def filter_even(val):
#     if val%2==0:
#         return True
# a=filter(filter_even,numbers)
# print(list(a))



'''reduce'''
# import functools
# L=[1,2,33,4,5,6,7]
# print(functools.reduce(lambda x,y:x if x>y else y,L))
# for i in n:
#     if 50<i:
#         print(sort(i))

