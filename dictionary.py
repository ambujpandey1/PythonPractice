# Dictonary
# 1. Linear Data type
# 2. Key Value
# 3. {.......}
# d={  key    value
#     'name':'python',
#     'fees':'6789',
#     'duration':'2 minur'
# }

# print(d['fees']) --> 6789
# print(d['name'])----->python
# for n in d:
#     print(n)--> key dega
#     print(d[n])--->value dega
# python dictionary.py




# d={  
#     'name':'python',
#     'fees':6789,
#     'duration':'2 minutes'
# }
# print(d,type(d))

# print(d['fees']) 
# print(d['name'])
# for n in d:
#     print(n)
#     print(d[n])









#  Dictionary Function
# get()
# keys() // in for loop use
# values()
# items()
# for Delete --> del, pop() uses keys
#  dict()
# update()
# clear()



# d={  
#     'name':'python',
#     'fees':6789,
#     'duration':'2 minutes'
# }

# for a in d.values():
#     print(a)

# n=d.get('fees')
# print(n)


# for a in d.keys():
#     print(a,"=",d[a])


# print(" ")

# for a,b in d.items():  #a=key,b=values
#     print(a,"=",b)


# del d['fees']
# print(d)


# a=d.pop('name')
# print(d)

# d=dict(name='Python',fees=234)
# print(d)


# d={  
#     'name':'python',
#     'fees':6789,
#     'duration':'2 minutes'
# }

# d.update({'fees':1000})
# print(d)

# d.clear()
# print(d)


#  inser element
# d['desc']="this is Python"
# print(d)

# #  update
# d['fees']=10009
# print(d)









#  Nested Dictionary

d={
    'First':{'name':'python','fees':1233,'duration':'2 monts'},
    'Second':{'name':'jave','fees':10000},
    'third':{'name':'cPP'}
}

print(d)
d['First']['fees']=9999
print(d)
print(d['Second'])
print(d['Second']['fees'])


# for k,v in d.items():
#     print(k,v)
#     print(k,v['duration'],v['fees'])