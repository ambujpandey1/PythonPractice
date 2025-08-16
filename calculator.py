# if elif else Statement  Basic Calculator

# a=int(input("Enter the First Number:-"))
# b=int(float(input("Enter the Second Number")))
# c=input("enter the oprator(+,-,*,/,%)")

# if c == '+':
#     print("Sum of a + b =",a+b)
# elif c == '-':
#     print("Substraction of a-b=",a-b)
# elif c == '*':
#     print("Multiply of two numbera*b=",a*b)
# elif c == '/':
#     print("Devision of a/b=",a/b)
# elif c == '%':
#     print("Reminder of a and b =",a%b)
# else:
#     print("Wrong Operator:")






#  or By only if Statemen



a=int(input("Enter the First Number:-"))
b=int(float(input("Enter the Second Number")))
c=input("enter the oprator(+,-,*,/,%)")

if c == '+':
    print("Sum of a + b =",a+b)
if c == '-':
    print("Substraction of a-b=",a-b)
if c == '*':
    print("Multiply of two numbera*b=",a*b)
if c == '/':
    print("Devision of a/b=",a/b)
if c == '%':
    print("Reminder of a and b =",a%b)
if c!='+' and c!="-" and c!='*' and c!='/':
    print("Wrong Operator:")

