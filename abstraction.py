from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class UPI(Payment):
    def pay(self, amount):
        print(f"paid {amount} through UPI")

class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid {amount} through CreditCard")

class NetBanking(Payment):
    def pay(self, amount):
        print(f"Paid {amount} through NetBanking")

class Wallet(Payment):
    def pay(self, amount):
        print(f"Paid {amount} through wallet")


def process_payment(payment,amount):
    payment.pay(amount)

process_payment(UPI(),1000)
process_payment(CreditCard(),2000)
process_payment(NetBanking(),3000)
process_payment(Wallet(),4000)
