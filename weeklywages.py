Hours=input('Enter Hours:')
Hourly_wage=int(input('Enter hourly wage:'))
Hours=Hours.split()
Week_hours=[int(x) for x in Hours] 
SUM = sum(Week_hours)
print(SUM)
if SUM<=40:
    print(SUM*Hourly_wage)
else:
    overtime=SUM-40
    print(40*Hourly_wage + overtime*(1.5)*Hourly_wage)
