from abc import ABC, abstractmethod
class BankAccount(ABC):
    def __init__(self, account_no, balance):
        self.account_no=account_no
        self.balance=balance

    @abstractmethod
    def withdraw(self, amount):
        pass

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:",amount)

    def check_balance(self):
        print("Current Balance:",self.balance)

class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance")

account = SavingsAccount("ACC101", 10000)
account.deposit(5000)
account.withdraw(3000)
account.check_balance()
