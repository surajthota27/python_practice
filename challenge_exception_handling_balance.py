class InsufficientFunds(Exception):
    pass
def withdraw(balance,amount):
    if amount>balance:
        raise InsufficientFunds('Insufficient mann')
    else:
        balance=balance-amount
        return balance
balance=int(input('Enter the balance: '))
amount=int(input('Enter the withdrawal amount: '))
try:
    balance=withdraw(balance,amount)
    print('Your remaining balance: ',balance)
except InsufficientFunds as e:
    print(e)
