#  polymorphism means same function name (but different signatures) being users for different types.

# l=[10,20,30,40]
# print(len(l))

# s="Welcome"
# print(len(s))




#  overloading
# Method overloading is one concept of polymorphism
# it comes under the elements of oops
# it is worked in the same method names and different arguments.
# arguments different will be based on a number of arguments and type of arguments






# class ws:
#     def displayinfo(self,name=''):
#         print("Welcome to Ws"+name)


# obj=ws()
# obj.displayinfo()
# obj.displayinfo('Ambuj')







# class Area:
#     def findarea(self,a=None,b=None):
#         if a!=None and b!=None:
#             print("Area of rectangle:",(a*b))
#         elif a!=None:
#             print("area of rectangle",(a*a))
#         else:
#             print("nothing to find")

# obj=Area()
# obj.findarea()
# obj.findarea(10)
# obj.findarea(10,20)










#  overriding
# Method overriding is the method having the same name with the same arguments
# it is implemented with inheritance also
# it mostly used for memory reducing processes







# class ws:
#     def displayinfo(self):
#         print("Welcome to gn:")

# class iip(ws):
#     def displayinfo(self):
#         super().displayinfo()      ## otherwise,, output -->Welcome to iip
#         print("Welcome to iip")

# obj=iip()
# obj.displayinfo()




class A:
    def showdata(self):
        print("I am A:")
class B(A):
    def showdata(self):
        print("I am in B:")

obj=B()
obj.showdata()

