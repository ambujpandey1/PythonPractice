
# Multiple inheritance (Only python support:)


class A:
    def displayA(self):
        print("Welcome to Gniot: A")

class B():
    def displayB(self):
        print("Welcome to Gniot: B")

class C(A,B):
    def displayC(self):
        print("Welcome to Gniot: C")

# obj=B()
# obj.displayA()
# obj.displayB()

obj=C()
obj.displayA()
obj.displayB()
obj.displayC()