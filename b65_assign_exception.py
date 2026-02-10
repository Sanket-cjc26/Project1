###1. devide two no input by user , handle zero division error
##
##try:
##     a=int(input("Enter value 1"))
##     b=int(input("Enter value 2"))
##     print(a/b)
##except ZeroDivisionError :
##    print("Can't Devide by zero")
##    

#2.ValueError
##
##try:
##    a=int(input("Enter value "))
##except ValueError:
##    print("Enter sring value only")

#3. Index error

##try:
##    l1=[1,2,4,5,6]
##    a=int(input("Enter index value yuo want to fetch"))
##    print(l1[a])
##except IndexError:
##    print("Index value incorrect")
##    

#4. ValueError, ZeroDivision
##
##try:
##     a=int(input("Enter value 1"))
##     b=int(input("Enter value 2"))
##     print(a/b)
##     
##except (ZeroDivisionError,ValueError) :
##    print("Invalid operation")

#5. Factorial of no

##class NegativeNumberError(Exception):
##    pass
##
##try:
##    a=int(input("Enter value"))
##    total=1
##    for i in range(1,a+1):
##        total*=i
##    print(total)
##except (ValueError, NegativeNumberError):
##    print("Wrong opreration")
##

#6. Dictionary

d1={1:"sanket" , 2:"sanket" , 3:"sanket" , 4:"sanket" , 5:"sanket" }
try:
    a=int(input("Enter index value yuo want to fetch"))
    print(d1[a])
except IndexError:
    print("Index not Found")

# 7.create a str variable and try calling  list.append() on it. Handle AttributeError

##try:
##    str1="sanket"
##    str1.append(a)
##
##except AttributeError:
##    print("Attribute Error")

#8. prints undefined variable NameError

##try:
##    a=1
##    b=3
##    print(c)
##except NameError:
##    print("Variable not defined")



#9.try-except-else-finally
##try:
##    a=int(input("Enter value 1"))
##    b=int(input("Enter value 2"))
##    c=(a/b)
##except ZeroDivisionError:
##    print("Can't devide by Zero")
##else:
##    print(c)
##finally:
##    print("Finally Block !")


#10. generic exception
##try:
##    a=int(input("Enter value 1"))
##    b=int(input("Enter value 2"))
##    print(a/b)
##except ZeroDivisionError:
##    print("Can't devide by Zero")
##except ValueError:
##    print("Wrong Value")

#11. single Exception
##try:
##    a=int(input("Enter value 1"))
##    b=int(input("Enter value 2"))
##    print(a/b)
##except (ZeroDivisionError, ValueError):
##    print("Wrong input")

#12.generic exception

##try:
##    a=int(input("Enter value 1"))
##    b=int(input("Enter value 2"))
##    str1='abc'
##    print(a+str1)
##    print(a/b)
##    print(c)
##except Exception as e:
##    print(e)
##






































