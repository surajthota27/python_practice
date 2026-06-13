def volume(l,b,h):
    print('length=%d breadth=%d width=%d'%(l,b,h))
    vol=l*b*h
    return vol
v1=volume(2,5,6)
print(v1)

#Positional vs Keyword Arguments
#Positional
v2=volume(10,5,6)
print(v2)

#Keyword
v3=volume(b=5,h=10,l=6)
print(v3)