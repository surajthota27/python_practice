def Strong_pass(str1):
    L1=[]
    for x in str1:
        L1.append(x)
    print(L1)
    if len(L1)>=8:
        for y in L1:
           if any(y.isupper() for y in L1) == True:
                if any(y.islower() for y in L1) == True:
                    if any(y.isdigit() for y in L1 ) == True:
                        return True,('accepted')
                    else:
                        print('Atleast one digit should be included.')
                else:
                    print('Atleast one lower case letter should be included')
        else:
               print('Atleast one upper case should be included')
    else:
        print('Insufficient characters in your password')

Strong_pass('hwegro74togr@H')

