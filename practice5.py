#1
def greet(name):
    return f"Hello, {name}!"
print(greet("Avinash"))
# greet() TypeError: greet() missing 1 required positional argument: 'name'

#2
def create_user(name,role="user",active=True):
    return {"name":name, "role":role,"active":active}
print(create_user("Alice"))
print(create_user("Bob","admin"))
print(create_user("Charlie",active=False))

# 3
def total(*args):
    return sum(args)
print(total(1,2,3,4))

def build_profile(**kwargs):
    return kwargs
print(build_profile(name="Avinash", age=22, city="Delhi"))

def mixed(a,*args,**kwargs):
    print(a)
    print(args)
    print(kwargs)
mixed(1,2,3,x=10,y=20)

# 4
def counter():
    count=0
    count+=1
    print(count)
counter()
counter()

count=0
def counter():
    # count=0
    global count
    count+=1
    return count
print(counter())
print(counter())

# 5
def validate_user(data):
    errors=[]
    # check name
    if not data.get("name"):
        errors.append("name is required")
    # check age
    age=data.get("age")
    if not isinstance(age,int) or isinstance(age,bool) or age < 18:
        errors.append("age must be an int >=18")
    # check email
    email=data.get("email","")
    if "@" not in email:
        errors.append("invalid email")
    return errors
print(validate_user({"name": "Alice", "age": 25, "email": "alice@example.com"}))  
print(validate_user({"name": "", "age": 15, "email": "bad"}))
