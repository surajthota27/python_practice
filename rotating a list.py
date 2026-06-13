L1=list(map(int,input('Enter 6 integers').split(' ')))
print(L1)
r=int(input('Rotate the list by: '))
print(r)
L2=L1[0:r:]
L3=L1[r::]
L4=L3+L2
print(L4)