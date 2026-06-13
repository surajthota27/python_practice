import statistics as st
def fun(*args):
    sum1=sum(args)
    average=st.mean(args)
    if sum1<=45:
        grade='Pass'
    else:
        grade='Fail'
    return sum1,average,grade
print(fun(11,22,33,44,55))