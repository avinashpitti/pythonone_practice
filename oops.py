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
        