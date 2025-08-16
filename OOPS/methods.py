class DemoClass:
    a=12
    def show(self):
        print(self.a)
        self.c=self.a*self.a
        print(self.c)
    def ss(self,a,b):
        print("Welocme to my WWEbsite:")
        print(a+b)

d=DemoClass()  # d--> object
d.show()
d.ss(20,30)