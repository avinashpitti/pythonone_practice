class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary


class Developer(Employee):
    def __init__(self, name, salary,language):
        super().__init__(name, salary)
        self.langugage=language

dev=Developer("Akash",50000,"Python")
print(dev.name)
print(dev.salary)
print(dev.langugage)


class Animal:
    def sound(self):
        print("Animal makes a sound.")

class Dog(Animal):
    def sound(self):
        super().sound()
        print("Dog barks")

# a=Animal()
d=Dog()

# a.sound()
d.sound()


class Person:
    def __init__(self,name):
        self.name=name
        print("Person initialized")

class Student(Person):
    def __init__(self, name,marks):
        super().__init__(name)
        self.marks=marks
        print("Student initialized")

s=Student("Rahul",85)
print(s.name)
print(s.marks)

class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def start(self):
        print("Car started")


c = Car()
c.start()


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def show_details(self):
        super().show_details()
        print(f"Department: {self.department}")


m = Manager("Varsha", 33000, "IT")
m.show_details()

# single inheritance
class Animal:
    def eat(self):
        print("eating")

class Dog(Animal):
    def bark(self):
        print("barking")

d=Dog()
d.eat()
d.bark()

# multiple inheritance : one child class inherits from two or more parent class
class Father:
    def skills_father(self):
        print("Driving")

class Mother:
    def skills_mother(self):
        print("Cooking")

class Child(Father,Mother):
    pass

c=Child()
c.skills_father()
c.skills_mother()


print("*************************************")
# multi level inheritance
class Animal:
    def eat(self):
        print("eating")

class Dog(Animal):
    def bark(self):
        print("barking")

class Puppy(Dog):
    def weep(self):
        print("weeping")

p=Puppy()
p.eat()
p.bark()
p.weep()


print("***************************")
# hierarchical inheritance : multiple child classes inherit from the same parent class
class Animal:
    def eat(self):
        print("eating")

class Dog(Animal):
    def bark(self):
        print("barking")

# both dog and cat inherit from parent(Animal) but they have their own methods.
class Cat(Animal):
    def meow(self):
        print("meowing")


d=Dog()
c=Cat()

d.eat()
c.eat()
d.bark()
# c.bark() cat object has no attribute bark
# d.meow() dog object has no attribute meow
c.meow()

print("****************************************")

# Hybrid Inheritance : is a combination of 2 or more inheritance types

class A:
    def method_a(self):
        print("Class A")

class B(A):
    pass

class C(A):
    pass

class D(B,C):
    pass

obj=D()
obj.method_a()

