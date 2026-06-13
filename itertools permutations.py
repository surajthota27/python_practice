import itertools as it
l1=[1,2,3,4]
permuts=it.permutations(l1,3)
x=list(permuts)
print(len(x))
for i in x:
    print(i)