l1=list(map(int,input('Enter the elements in the list: ').split(' ')))
l2=[x for x in l1 if x%2==0]
print(l2)
l3=[x for x in l1 if x%2!=0]
print(l3)