#Iterators
L1=[1,2,4]
he=iter(L1)
print(next(he))
print(next(he))
print(next(he))

#Generators
def is_range(n):
    i=0
    while i<n:
        yield i 
        i=i+1
m=is_range(6)
print(next(m))

#Example2
L1=['sun','mon','tue','wed','thur','fri','sat']
i=0
while True:
    print(L1[i])
    i=i+1

