# str='AmbujPandey'
# print(str[1:4:2])

# Check prime number pf given number:

n=int(input("Enter the number for checking whether it is prime or not:"))

flag=False

if n==1:
    print(n," is not a prime number:")
elif n>1:
    for i in range(2,n):
        if (n%i)==0:
            flag=True
            break


if (flag):
    print(n,"Given number is not  a prime number:")
else:
    print(n,"Given  number is a prime number:")




#  check the given number is armstrong or not


num = int(input("Enter the number for checking:"))

sum = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10  # Use integer division to maintain integer values

if sum == num:
    print(num, "is an Armstrong number.")
else:
    print(num, "is not an Armstrong number.")










#  python code for  print fobonachi seris

num=int(input("How many terms:?"))

n1=0
n2=1
count=0

if num<=0:
    print("Pleas gives Positive integer:")
elif num==1:
    print(n1)
else:
    while count<=num:
        print(n1)
        n=n1+n2
        n1=n2
        n2=n
      
        count+=1







#leap year
# Python program to check if year is a leap year or not

year = 2000


if (year % 400 == 0) and (year % 100 == 0):
    print("{0} is a leap year".format(year))

elif (year % 4 ==0) and (year % 100 != 0):
    print("{0} is a leap year".format(year))


else:
    print("{0} is not a leap year".format(year))




# Function to check if a number is palindrome or not
def is_palindrome(num):
    
    num_str = str(num)
   
    reversed_str = num_str[::-1]
  
    if num_str == reversed_str:
        return True
    else:
        return False

num = int(input("Enter a number: "))


if is_palindrome(num):
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")









#  find factorial of a number

def factorial(x):
    if x == 1:
        return 1
    else:
        return (x * factorial(x-1))


num = 7

result = factorial(num)
print("The factorial of", num, "is", result)






rows = 6

for i in range(rows):
    
    for j in range(i):
        
        print(i, end=' ')
    
    print('')