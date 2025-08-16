import random

# Number guessing gamed python 
cnum=random.randrange(1,101)
a=int(input("Enter any Number betbeen 1 and 100:...>"))
if a>cnum:
    print("Computer number:",cnum)
    print("Your guss number is high")
elif cnum>a:
    print("Computer number:",cnum)
    print("Your guess number is to low")
elif a==cnum:
    print("Computer number:",cnum)
    print("Guss number is same")


