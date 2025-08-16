# a="waelcome to my PAge"  #index 0 to 17

# print(len(a))
# print(a[6])   # get element by indexing
# print(a[-12])
# print(a[-1])




# slising

# print(a[0:])


# print(a[0: :2])


# print(a[-1: :-1])  # Reverse the String


# print(len(a))  # 18
# for i in range(len(a)):
#     print("index",i,":",a[i])









# for i in range(len(a)-1,-1,-1):
#     print("index ",i,":",a[i])




#  Direct Pass String

# for i in a:
#     print(i)









# Python string Function
# lower()
# upper()
# title()  First letter of all Word wil in caiptal letter
# capitalize()  First letter of senteces is caiptal
# find()
# index()
# isalpha() True if alphabet
# isdigit()  
# isalnum()  True if digit and char

# work on ASSCI valu:
# chr()
# ord()


# print(a.lower())
# print(" ")
# print(a.upper())
# print(" ")
# print(a.title())
# print(" ")
# print(a.capitalize())
# print(" ")
# print(a.find('e'))
# print(a.find('e',4)) # start from 4
# print(" ")
# print(a.index('e'))
# print(" ")
# a='ambuj'
# print(a.isalpha())
# print(" ")
# a='1233'
# print(a.isdigit())
# print(" ")
# a='123drfdr'
# print(a.isalnum())




# y=chr(69)
# print(type(y),y)


# y=ord('A')   # only one element pass
# print(type(y),y)













# Python formating 
# format() function


a="Welcome {} to my {} page".format("hello",20)
print(a)
#           index     index
a="Welcome {1} to my {0} page".format("hello",20)
print(a)



a="Welcome {x} to my {y} page".format(x=30,y=20)
print(a)


#            :10 char space or:>10
a="Welcome {x:10} to my {y} page".format(x=30,y=20)
print(a)



#            :10 char space in center
a="Welcome {x:^10} to my {y} page".format(x=30,y=20)
print(a)


#            :10 char space left
a="Welcome {x:<10} to my {y} page".format(x=30,y=20) 
print(a)










