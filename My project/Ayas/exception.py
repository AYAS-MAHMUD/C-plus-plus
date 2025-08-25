# l= (m for m in range(1,11) if m%2==0)
# print(type(l))

# while True:
#     try: 
#         print(next(l),end=" ")
#     except StopIteration:
#         break


# a=int(input("Enter first number:"))
# b=int(input("Enter second number:"))
# try:
#     div=a/b 
#     print(div) #if div er jaigai "de" di "NameError"
#     a=[2,5,6,7,8]
#     print(a[7]) # IndexError
# except ZeroDivisionError: # 10/0 is ZeroDivisionError
#     print("devide by Zero is not allowed ")
# except NameError:
#     print("Variable name is wrong")
# except IndexError:
#     print("Index is wrong")
# print("rest of code")



# a=int(input("Enter a :"))
# b=int(input("Enter b :"))
# try:
#     div=a/b
#     print(div)
# except Exception as bar:
#     print(bar)
#     print(bar.__class__)

# print("Rest of code")

class BalanceExceptionError(Exception):
    pass

class AttemptExceptionError(Exception):
    pass
attemps = 1

def withdrow():
    global attempts
    saved_pin = 12345
    balance=10000
    pin = int(input("Enter the PIN:"))
    if pin==saved_pin:
        try:
            amt = float(input("Enter amount to withdrow:"))
            temp_bal=balance-amt
            if temp_bal<1000:
                raise BalanceExceptionError("Insufficient balace")
            balance=balance-amt
            print("Remained balance is:",balance)
        except Exception as var:
            print(var)
    else:
        ans = input("Do you ant to continue again:(y/n):")
        if ans.lower()=='y':
            attemps+=1
            try:
                if attemps==4:
                    raise AttemptExceptionError("Too many attemps, your account is blocked for an hour")
            except Exception as var:
                print(var)
                
                
            else:
                withdrow()
        else:
            print("Thank you")
            return

withdrow()









