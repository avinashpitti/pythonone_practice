# 1
point=(10,20,30)
print(point[0],point[-1])
print(len(point))
# point[0]=99 #tuple object doesn't support item assignment
x,y,z=point
print(x)
print(y)
print(z)

# 2
coords = (12.5, 45.8)
a,b=coords
print(a,b)
a,b=b,a
print(a,b)

# 3
a={1,2,3,4,5}
b={4,5,6,7}
print(a | b, a & b, a-b,a^b)
a.add(6)
print(a)
a.remove(3)
print(a)
# a.remove(999) # KeyError
a.discard(999) # NoError

#4
tags = ["python", "web", "python", "api", "web", "flask"]
tags=list(set(tags))
tags.sort()
print(tags)
# 5
nums = list(range(1000000))
t1=999999 in nums
num_set=set(nums)
t2=999999 in num_set
print(t1,t2)
