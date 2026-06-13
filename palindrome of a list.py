L1=list(map(int,input('Enter a list: ').split(' ')))
if L1==L1[::-1]:
    print('It is a palindrome')
else:
    print('Not a palindorme')