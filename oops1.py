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