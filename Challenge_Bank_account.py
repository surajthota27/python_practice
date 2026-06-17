class InsufficientBankBalance(Exception):
    pass
class Bank_Account:
    acc_counter = 1000
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance
        Bank_Account.acc_counter +=1
    def deposit(self,amount):
         self.balance += amount
         return self.balance
    def withdraw(self,amount):
        if amount<self.balance:
            self.balance-=amount
            return self.balance
        else:
            raise InsufficientBankBalance('no funds reeee')
r=Bank_Account('John',5000)
print(r.deposit(40000))
print(r.withdraw(46000))