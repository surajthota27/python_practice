L1=[1,2,3]
L2=[4,5,6]

print(L1[1:3:]+L2[0:2:])
print(L2[-2::-1]+L1[-1:-3:-1])
L2.extend([3,4,5])
print(L2*2)
L3=L2*2
print(10 in L3)
for x in L3:
    print(x)
print(L1,L2,L3)