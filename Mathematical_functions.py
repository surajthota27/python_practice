# absolute function abs(x,/)
abs(70)
abs(-70.12)
abs(3+4j)

# power function pow(base,exp,mod="None",/)
pow(2,3)
pow(10,-2)
pow(10,3,3) #means 1000 % 3 === 1

# round function round(number,ndigits="None",/)
round(4.4)
round(4.6)
round(4.5)
round(5.5) #Bankers Ronding - rounding to nearest even number
round(3.43656,2)

# divmod function divmod(a,b,/) returns (quotient,remainder)
divmod(10,3)

#minimum function min(iterable,*,key="none",default="None")
min([1,2,3,54,])
min([12,-10,-2,2,0])
min([12,-10,-2,2,0],key=abs)
min([])
min([],default="Emptylist")

#maximum function same as min funxtion

#sum function sum(iterable,start=0,/)
sum([1,3,4,45])
sum([1,35,5,6],start=20)

#eval('str',globals="none",locals="none")
eval('10*10*8-6')
global_dict = {'x':15,'y':14}
local_dict = {'z':10}
eval('x+y+z',global_dict,local_dict)