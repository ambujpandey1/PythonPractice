# l=[]
# for a in range(1,101):
#     l.append(a)

# print(l)

# #  comprehension
# n=[m for m in range(1,101)]
# print(n)


n=[m for m in range(1,101) if m%2==0]
print(n)


s="Hello"
d=[g for g in s]
print(d)