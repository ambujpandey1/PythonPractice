# if Satement

# a=11
# if a%2==0:
#     print("Even number:")
# # not give any number in if stement if true than execcute otherwise not give any valu

# a=10
# if a%2==0:
#     print("Even number:")




#  if else stetment

# a=int(input("Enter the number:-"))
# if a%2==0:
#     print("Even Number:")
# else:
#     print("Odd Number")    





# if elif else Statement  Basic Calculator

a=int(input("Enter the First Number:-"))
b=int(float(input("Enter the Second Number")))
c=input("enter the oprator(+,-,*,/,%)")

if c == '+':
    print("Sum of a + b =",a+b)
elif c == '-':
    print("Substraction of a-b=",a-b)
elif c == '*':
    print("Multiply of two numbera*b=",a*b)
elif c == '/':
    print("Devision of a/b=",a/b)
elif c == '%':
    print("Reminder of a and b =",a%b)
else:
    print("Wrong Operator:")