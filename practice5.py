import copy
a=[[1,2],[3,4]]
b=copy.deepcopy(a)
b.append([5,6,7])
a.append([77,88])
a[0][1]=99
print(a)
print(b)

a=[1,2,3]
b=[1,2,3]
c=a
print(a ==b)
print(a is b)
print(a==c)
print(a is c)
print(id(a))
print(id(b))
print(id(c))