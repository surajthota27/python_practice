import math as m
class Circle:
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return 2* m.pi * self.radius
    def circum(self):
        return (m.pi)*pow(self.radius,2)
c=Circle(5)
print(c.area())
print(c.circum())