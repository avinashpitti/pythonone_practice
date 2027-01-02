class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance

    def __str__(self):
        return f"{self.owner}'s account (Balance : {self.balance})"

    def __repr__(self):
        return f"BankAccount('{self.owner}',{self.balance})"

    def __add__(self, other):
        return self.balance+other.balance

    def __eq__(self, other):
        return self.balance==other.balance


acc1=BankAccount("Asha",500)
acc2=BankAccount("Rahul",200)

print(acc1)
print(repr(acc1))
print(acc1+acc2)
print(acc1==acc2)


print("*************************************")

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance   # Internal attribute

    @property
    def balance(self):
        """Getter: runs when you read acc.balance"""
        return self._balance

    @balance.setter
    def balance(self, value):
        """Setter: runs when you assign acc.balance = value"""
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    @balance.deleter
    def balance(self):
        """Deleter: runs when you do del acc.balance"""
        print(f"Resetting {self.owner}'s balance to 0")
        self._balance = 0


acc = BankAccount("Asha", 500)

print(acc.balance)    # Calls getter -> 500 (no parentheses!)
acc.balance = 800     # Calls setter -> updates _balance to 800
print(acc.balance)    # 800

# acc.balance = -100  # Calls setter -> raises ValueError: Balance cannot be negative

del acc.balance       # Calls deleter -> prints message and sets _balance to 0
print(acc.balance)    # 0

    