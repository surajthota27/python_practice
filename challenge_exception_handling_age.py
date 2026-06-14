class InvalidAgeError(Exception):
    pass
def WorkAge(a):
    if a<60 and a>18:
        return True
    else:
        raise Exception('Age Limit should be between 18-60')
   
a=int(input('Enter the age: '))
try:
    WorkAge(a)
    print('You can Join Work')
except InvalidAgeError as e:
    print(e)

        