#1. iterable method
L1=[(1,'one'),(2,'two'),(3,'three')]
d1={x:y for x,y in L1}
print(type(d1))
print(d1)

#2. zip function
L2=[1,2,3,4,5]
L3=['One','Two','Three','Four']
d2={x:y for x,y in zip(L2,L3)}
print(d2)

#3. enumerated function
L4=[4,5,6,7,8]
d3={x:y for x,y in enumerate(L4,start=1)}
print(d3)