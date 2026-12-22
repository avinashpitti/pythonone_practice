# 1
my_name="avinash"
my_age=22
height=1.56
is_student=True

print(type(my_name)) 
print(type(my_age)) 
print(type(height)) 
print(type(is_student)) 

# 2

data="123"
data=int(data)
print(data+10)

data1="45.67"
data1=float(data1)
print(data1*2)

# 3

x=10
y=3
print(x//y)
print(x/y)
print(x%y)
print(x**3)

# 4
# print(int("3.14")) valueError
a="3.14"
a=float(a)
a=int(a)
print(a)

# 5

age=input("Enter your age : ")
if age.isdigit():
    age=int(age)
    print(f"User age is {age} years old.")
else:
    print("Invalid age")