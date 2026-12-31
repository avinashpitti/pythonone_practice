class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

class Cow:
    def sound(self):
        print("Moo")

animals=[Dog(),Cat(),Cow()]

for animal in animals:
    animal.sound()



# Method overriding

class Animal:
    def sound(self):
        print("Animal sound")

    def eat(self):
        print("Animal eats")

    def sleep(self):
        print("Animal sleeps")

class Dog(Animal):
    def sound(self):
        print("Bark")

d=Dog()
d.sound()
d.eat()
d.sleep()



# Duck typing: python focuses on what an object can do rather than its actual class.

class Dog:
    def sound(self):
        print("Bark")


class Cat:
    def sound(self):
        print("Meow")


def make_sound(animal):
    animal.sound()


make_sound(Dog())
make_sound(Cat())

# operator overload: python operators can behave differently depending on the data types.
print(10+20)
print("Hello "+"world")
print([1,2]+[3,4])


class Bird:
    def move(self):
        print("Flying")

class Fish:
    def move(self):
        print("Swimming")

def movement(obj):
    obj.move()

movement(Bird())
movement(Fish())


class UPI:
    def pay(self):
        print("Payment through UPI.")

class CreditCard:
    def pay(self):
        print("Payment through Credit Card.")

def process_payment(payment):
    payment.pay()


process_payment(UPI())
process_payment(CreditCard())