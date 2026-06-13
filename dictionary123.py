d1={1:'One',2:'two',3:'three'}
print(d1)
print(type(d1))
d2={1:'One',2.5:(1,2),(1,5):(2,4),(1,2):'four'}
print(d2)
for i in d2:
    print(i,d2[i])
# 3 ways of creating the dictionary
#1. iterabe pairs
d3=dict([(1,'one'),(2,'two'),(3,'three'),(4,'four')])
print(d3)
#2.zip pairs
L1=[1,2,3,4,5,6]
L2=['one','two','three','four','five','six']
d4=dict(zip(L1,L2))
print(d4)
#3. enumerate function
L1=['one','two','three','four','five']
d5=dict(enumerate(L1))
print(d5)
d6=dict(enumerate(L1,start=1))
print(d6)

