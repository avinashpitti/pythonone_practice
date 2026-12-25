def add_item(item,box=[]):
    box.append(item)
    return box
print(add_item("API"))
print(add_item("DB"))
print(add_item("CLOUD"))

a=[[1,2],[3,4]]
b=a[:]
b[0][0]=99
print(a[0][0],b[0][0])

from practice5 import mul
print(mul(8,9,12))