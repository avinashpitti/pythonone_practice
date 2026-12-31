# public attribute : public attributes can be accessed and modified from outside the class.

class BankAccount:
    def __init__(self,balance):
        self.balance=balance

account=BankAccount(5000)
print(account.balance)
account.balance=1000000
print(account.balance)


# protected attribute : A single underscore indicates that an attribute is intended for internal use.
class BankAccount:
    def __init__(self,balance):
        self.balance=balance

account=BankAccount(5000)
# print(account.__balance)


# controlled access using methods
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.__balance:
            print("Balance is insufficient")
        else:
            self.__balance -= amount
            print("Withdrawal successful")

    def show_balance(self):
        print(f"Balance: {self.__balance}")


account = BankAccount(5000)

account.deposit(100)
account.withdraw(4000)
account.withdraw(45799)
account.show_balance()