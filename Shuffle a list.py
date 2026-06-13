import random as rd
x=rd.random()
y=rd.randint(1,100)
for z in range(6):
    print(rd.randint(1,3))
rd.seed(10)
for i in range(2):
    print(rd.randint(1,10))


l1=[1,2,3,4,5,6,7]
rd.shuffle(l1)
print(l1)

