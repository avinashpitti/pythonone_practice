def get_min_max(nums):
    return min(nums),max(nums)
low,high=get_min_max([4,2,5,9,6])
print(low,high)
x=10
def show():
    global y
    y=5
    print(x)
    print(y)
show()
print(x)
print(y)
print(y)

def change():
    x=20
    print(x)
    print(x)
change()
print(x)

count=0
def increment():
    global count
    count+=1
increment()
increment()
print(count)

def add_all(*args):
    return sum(args)
print(add_all(2,3,4,5))
print(add_all(2,3,4,5,6))


def show_profile(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} :{value}")
show_profile(name="Avinash",age=22,city="Bengaluru")

val=lambda x:x**5
print(val(3))
add=lambda a,b:a+b
print(add(20,45))

nums=[1,2,3,4]
cubes=tuple(map(lambda x:x**3,nums))
print(cubes)
squares=list(map(lambda x:x**2,nums))
print(squares)

numbers=[i for i in range(1,10)]
evens=list(filter(lambda x:x%2==0,numbers))
print(evens)

vals=(i for i in range(1,10))
odds=tuple(filter(lambda x:x%2 != 0,vals))
print(odds)

fruits=["mango","dragon","banana","kiwi","apple","cherry"]
sort=sorted(fruits,reverse=True)
print(sort)

from functools import reduce
nums = [1, 2, 3, 4]
total = reduce(lambda acc, x: acc + x, nums)
print(total)  # Output: 10

print(list(map(lambda x:x+1,[10,20,30])))

print(sorted([('A',30),('B',10),('C',20)],key=lambda item:item[1]))

def mul(a,b,c):
    return a*b*c
print(mul(3,5,7))

def outer(name):
    def inner():
        print(f"Hello, {name}!")
    inner()
outer("Avinash")
# inner()

# closures(remembering outer variables)
def make_multiplier(n):
    def multiply(x):
        return x*n
    return multiply
double=make_multiplier(2)
triple=make_multiplier(3)
print(double(5))
print(triple(5))

# non local keyword
def make_counter():
    count=0
    def increment():
        nonlocal count
        count+=1
        return count
    return increment
counter=make_counter()
print(counter())
print(counter())
print(counter())


def make_adder(n):
    def make_add(x):
        return n+x
    return make_add
add_ten=make_adder(10)
print(add_ten(5))