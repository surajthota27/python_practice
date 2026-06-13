original={'a':1,'b':2,'c':1,'d':2,'e':3,'f':4}
inverted={}
for x,y in original.items():
    if y not in inverted:
        inverted[y]=[x]
    else:
        inverted[y].append(x)
print(inverted)