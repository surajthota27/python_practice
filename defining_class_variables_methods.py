class Rectangle:
    count = 0
    def __init__(self,l=1,b=1):
        self.length = l #instance variable
        self.breadth = b #instance variable
        Rectangle.count+=1
    def area(self):
        return self.length*self.breadth
    def perimeter(self):
        return 2*(self.length+self.breadth)
    @classmethod
    def ret_count(cls):
        return cls.count
    @staticmethod
    def cal_area(length,breadth):
        return length*breadth
    
r=Rectangle()
r1=Rectangle()
r2=Rectangle()
#print(Rectangle.count)
#print(r2.ret_count())
print(Rectangle.ret_count())
print(Rectangle.cal_area(43,32))
print(r1.area())