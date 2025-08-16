l=[10,20,30,40]
l1=[3,4,77,88,99]

t= len(l)
for a,b in zip(l,l1):
    print(a,b)


# or 
for i in range(t):
    print(l[i],l1[i])