def fun(*args):
    print(args)
    for x in args:
        if type(x)==int:
            print(x)
(fun(11,1.1,'hellow','hecker',[11,22,33]))

def fun1(*args):
    print(args,len(args))

L1=[1,2,3]
fun1(*L1) #unpacking the list