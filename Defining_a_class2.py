class Rectangle:
    def __init__(self,l=1,b=1):
        self.length = l
        self.breadth = b
        print(id(self))
    def area(self):
        return self.length * self.breadth
    def perimeter(self):
        return 2*(self.length + self.breadth)
r=Rectangle()
print(r.length)
print(r.breadth)
print(r.area())
print(r.perimeter())
