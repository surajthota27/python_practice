users=['John','bob','alex','alice','charlie','John','alex','alice','John','alice']
d1={}
i=1
for x in users:
    if x in d1:
        d1[x]+=1
    else:
        d1[x]=1

print(d1)