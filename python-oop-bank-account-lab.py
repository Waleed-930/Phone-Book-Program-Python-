from datetime import datetime

class BankAccount:
    def __init__(self):
        self.balance = 0

    def get_balance(self):
        return self.balance


class Deposit:
    def __init__(self, account, amount):
        self.account = account
        self.amount = amount
        self.date = datetime.now()

    def process(self):
        self.account.balance += self.amount

    def display(self):
        print(f"Deposited {self.amount} SAR at {self.date}")


class Withdraw:
    def __init__(self, account, amount):
        self.account = account
        self.amount = amount
        self.date = datetime.now()

    def process(self):
        if self.amount > self.account.balance:
            print("Not enough balance!")
        else:
            self.account.balance -= self.amount

    def display(self):
        print(f"Withdrew {self.amount} SAR at {self.date}")


acc = BankAccount()

d1 = Deposit(acc, 2000)
d1.process()
d1.display()

w1 = Withdraw(acc, 500)
w1.process()
w1.display()

print("Current Balance:", acc.get_balance())