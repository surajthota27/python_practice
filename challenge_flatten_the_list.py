L=[1,2,3,[4,5,[6,7],[8,9]],[5,6]]
L1=[]
def flattenfun(L):
    for i in L:
        if type(i)==int:
            yield i
           # L1.append(L[i])
        else:
            yield from flattenfun(i)
print(list(flattenfun(L)))