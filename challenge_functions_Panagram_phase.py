def fun(y):
    y=set(x.lower() for x in y if x.isalpha())
    z=len(y)
    return z
print(fun('The quick brown fox jumps over a lazy dog'))

