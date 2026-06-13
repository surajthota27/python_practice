L1=[1,2,3,4]
L2=[5,6,7,8]
i=0
j=0
L3=[]
for x in L1:
    for y in L2:
        if i<len(L1) and j<len(L2):
            if i==j:
                z=L1[i]+L2[j]
                print(z)
                L3.append(z)
                
                i=i+1
                j=j+1
print(L3)