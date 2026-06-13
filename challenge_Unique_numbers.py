def fun(*args):
    S1=set(args)
    print(S1)
    print(type(S1))
    S3=list(S1)
    print(S3)
    return args,S3
fun(print(list(map(int,input('enter the numbers:').split(',')))))