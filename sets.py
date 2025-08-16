# 1.onorderd and unindex
# 2.{} or set()
# 3. unque value is StopIteration



# s={10,20,30,10}
# print(s)
# print(type(s))
# print("")

# for i in s:
#     print(i)






#  sets Function

# 1. set()
# 2. add()
# 3. pop()
# 4. remove()
# 5. clear()
# 6. discard()
# 7.update()



l=[10,20,30]  # list
print(type(l))
s=set(l)
print(s)  
print(type(s))

s.add(23)
print(s)

s.pop()
print(s)
s.remove(23)
print(s)



s.discard(20)
print(s)



s.clear()
print(s)

s={10,23,45,67}
l=[10,20,30]
s.update(l)
print(s)

for i in s:
    print(i)