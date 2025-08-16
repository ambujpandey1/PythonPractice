# l=[10,20,30,40,50,"Hellow"]
# print(l[0:2])
# print(l[0::2])
# print(l[3:])
# print(l[-1::-2])
# print(l[-1::-1])



#  list itration

l=[10,20,30,40]
a=len(l)
for i in range(a):
    print(l[i])
#  or
for  i in l:
    print(i)


#  reverse list
print(" ")
for i in range(a-1,-1,-1):
    print(l[i])
