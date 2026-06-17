class Rectangle:
    def __init__(self,l=9,b=1):
        self.length = l
        self.breadth = b
    @property
    def length(self):
        return self._length
    @length.setter
    def length(self,l):
        if l>=0:
            self._length = l
        else:
            self._length = 1
r=Rectangle(5,3)
r.length=199
print(r.length)

