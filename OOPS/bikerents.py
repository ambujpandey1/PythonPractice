# 1.Display avilble bikes 
# 2. Requested a bike for rent(100 Rs--> 1qty)
# 3 Exit


class bikeshop:
    def __init__(self,stock):
        self.stock=stock
    def displaybike(self):
        print("Total Bikes",self.stock)
    def rentforbike(self,q):

        if q<=0:
            print("Enter the Postive value or greter then zero:")
        elif q>self.stock:
            print("Pleas Enter the value less then stock.")
        else:
            self.stock=self.stock-q
            print("Total Price:",q*100)
            print("Total Bikes",self.stock)

while True:
    obj=bikeshop(100)
    uc=int(input('''
    1. Display Stock
    2 Rent a Bike
    3 Exit
    '''))


    if uc==1:
        obj.displaybike()
    elif uc==2:
        n=int(input("Enter the Quantity......"))
        obj.rentforbike(n)
    else:
        break
    
        