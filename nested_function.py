##def Outer():
  #  print('hecker234')
  #  def Inner():
   #     print('hecker456')
    #Inner()
#Outer()

def TotalArea(l,b,h):
    def area(d1,d2):
        area = d1*d2
        return area
    TotalArea=2*(area(l,b)+area(b,h)+area(h,l))
    return print(TotalArea)
TotalArea(12,6,5)