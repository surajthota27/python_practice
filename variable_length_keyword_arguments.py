def fun(**args):
    print(args)
    for item in args.items():
        if item[0]=='b':
            print(item[1])

fun(a=1,b=2,c=3,d=4)