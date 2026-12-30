class User:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def greet(self):
        return f"Hello, I am {self.name} and {self.age} years old."
    def __str__(self):
        return f"User(name={self.name},age={self.age})"

u1=User("Alice",25)
u2=User("Bob",30)

print(u1)
print(u2)
print(u1.name)
print(u1.age)
print(u2.name)
print(u2.age)
print(u1.greet())
print(u2.greet())


class Book:
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
        self.is_read=False
    def mark_as_read(self):
        self.is_read=True
    def __str__(self):
        status="Read" if self.is_read else "unread"
        return f"{self.title} by {self.author} ({self.pages} pages) -{status}"

b1=Book("Cinderella","Mark antony",330)
print(b1)
b1.mark_as_read()
print(b1)

class Phone:
    def __init__(self,brand,battery):
        self.brand=brand
        self.battery=battery
    def charge(self):
        self.battery=100
        print(f"{self.brand} is now charged to {self.battery}%")      

p1=Phone("Pixel",40)
print(p1.brand)
p1.charge()


class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def bark(self):
        return f"{self.name} says woof!"

dog1=Dog("Bruno",3)
dog2=Dog("Misty",5)

print(dog1.bark())
print(dog2.age)

class BankAccount:
    interest_rate=0.05
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        if amount <=0:
            print("amount must be positive")
            return False
        self.balance+=amount
        return True

    def add_interest(self):
        self.balance+=self.balance*self.interest_rate
        return self.balance

    def withdraw(self,amount):
        if amount <=0:
            print("amount must be positive")
            return False
        if amount > self.balance:
            print("Insufficient balance")
            return False
        self.balance-=amount
        return True
    def show(self):
        print(self.owner)
        print(self.balance)

acc1 = BankAccount("Asha", 100)
acc1.deposit(-50)
acc1.withdraw(-500)
acc1.withdraw(30)
acc1.show()

acc2=BankAccount("Rahul",500)
acc2.deposit(200)
acc2.show()
acc2.withdraw(800)
acc2.withdraw(300)
acc2.show()

acc3=BankAccount("Meena",1000)
print(acc3.add_interest())