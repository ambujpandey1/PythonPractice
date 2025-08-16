# class  student:
#     def __init__(self):
#         self.__name=""
#     def getname(self):
#         return self.__name
#     def setname(self,name):
#        self.__name=name 

# obj=student()
# obj.setname("Testing")
# name=obj.getname()
# print(name)


# EncapsulTION-------> Private
# An objects variables should not always be directly accessible.
# the methods can ensure the correct values are set. if an incorrect value is set the method can return an error

class stydent():
    __name="Ravi"
    def __init__(self):
        print(self.__name)
        self.__displayinfo()
    def __displayinfo(self):
        print("Welcome to my web:")

obj=stydent()
