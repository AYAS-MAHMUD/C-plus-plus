# def func():
#     yield "hello world"
#     yield "my name is mohammad ayas"

# a=func()
# print(next(a))
# print(next(a))
import sys
l= (m for m in range(1,11) if m%2==0)
print(type(l))
# while True:
#     try: 
#         print(next(l),end=" ")
#     except StopIteration:
#         break