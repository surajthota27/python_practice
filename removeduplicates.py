L1=list(map(int,input('Enter 10 integers:').split(' ')))
print(L1)
L2=[]
for x in L1:
    if x not in L2:
        L2=(L2.append(x))
        print(L2)