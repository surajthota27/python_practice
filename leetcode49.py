L1=['eat','tea','tan','ate','nat','bat']
def GroupAna(L1):
    for x in L1:
        for y in L1:
            if x!=y:
                if sorted(x)==sorted(y):
                    return ([x,y])
                else:
                    GroupAna(L1)
print(GroupAna(L1))
