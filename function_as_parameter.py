def sum(x,y):
    sum=x+y
    return sum
def sub(x,y):
    sub=x-y
    return sub
def multiply(x,y):
    multiply=x*y
    return multiply
def arithmatic(f,x,y):
    return f(x,y)

print(arithmatic(sum,7,5))
print(arithmatic(sub,7,5))
print(arithmatic(multiply,7,5))
