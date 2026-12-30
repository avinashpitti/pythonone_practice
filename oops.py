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

# class BankAccount:
#     interest_rate=0.05
#     def __init__(self,owner,balance=0):
#         self.owner=owner
#         self.balance=balance
#     def deposit(self,amount):
#         if amount <=0:
#             print("amount must be positive")
#             return False
#         self.balance+=amount
#         return True

#     def add_interest(self):
#         self.balance+=self.balance*self.interest_rate
#         return self.balance

#     def withdraw(self,amount):
#         if amount <=0:
#             print("amount must be positive")
#             return False
#         if amount > self.balance:
#             print("Insufficient balance")
#             return False
#         self.balance-=amount
#         return True
#     def show(self):
#         print(self.owner)
#         print(self.balance)

# acc1 = BankAccount("Asha", 100)
# acc1.deposit(-50)
# acc1.withdraw(-500)
# acc1.withdraw(30)
# acc1.show()

# acc2=BankAccount("Rahul",500)
# acc2.deposit(200)
# acc2.show()
# acc2.withdraw(800)
# acc2.withdraw(300)
# acc2.show()

# acc3=BankAccount("Meena",1000)
# print(acc3.add_interest())


class BankAccount:
    interest_rate = 0.05

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @classmethod
    def from_string(cls, data_str):
        owner, balance = data_str.split("-")
        return cls(owner, int(balance))

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0

    def deposit(self, amount):
        if not self.is_valid_amount(amount):
            print("amount must be positive")
            return False
        self.balance += amount
        return True

    def add_interest(self):
        self.balance += self.balance * self.interest_rate
        return self.balance

    def withdraw(self, amount):
        if not self.is_valid_amount(amount):
            print("amount must be positive")
            return False
        if amount > self.balance:
            print("Insufficient balance")
            return False
        self.balance -= amount
        return True

    def show(self):
        print(self.owner)
        print(self.balance)



BankAccount.set_interest_rate(0.07)
print(BankAccount.interest_rate)          
print(BankAccount.is_valid_amount(-5))    

acc = BankAccount.from_string("Asha-500")
acc.show()                                
acc.deposit(-50)                          
acc.withdraw(100)                         
acc.show()                                



class Laptop:
    category="Electronics"
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def show_details(self):
        print(self.brand)
        print(self.price)
    @classmethod
    def change_category(cls,new_category):
        cls.category=new_category

e1=Laptop("Dell",55000)
e2=Laptop("HP",48000)

e1.show_details()
e2.show_details()

print("Before :",Laptop.category)
Laptop.change_category("Computers")
print("After :",Laptop.category)
print("e1 category:",e1.category)
print("e2 category:",e2.category)


class Calculator:
    @staticmethod
    def add(a,b):
        return a+b
print(Calculator.add(10,20))


class BankAccount:
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0
print(BankAccount.is_valid_amount(500))
print(BankAccount.is_valid_amount(-100))


class Employee:
    company = "Google"

    def show_name(self):
        print(self.name)

    @classmethod
    def show_company(cls):
        print(cls.company)

    @staticmethod
    def calculate_bonus(salary):
        return salary * 0.10

class Calculator:

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def is_even(num):
        return num % 2 == 0


print(Calculator.multiply(5, 4))
print(Calculator.is_even(10))
print(Calculator.is_even(7))
print("*************************************")
class Student:
    school="ABC School"
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def show_details(self):
        print(f"Name: {self.name}, Marks: {self.marks}, School: {self.school}")
    @classmethod
    def change_school(cls,new_school):
        cls.school=new_school
    @staticmethod
    def is_passed(marks):
        if marks>=40:
            return True
        return False

s1=Student("Akash",80)
s2=Student("Chandu",34)

s1.show_details()
s2.show_details()

print("Akash Passed :",Student.is_passed(s1.marks))
print("Chandu Passed :",Student.is_passed(s2.marks))

Student.change_school('XYZ School')
s1.show_details()
s2.show_details()