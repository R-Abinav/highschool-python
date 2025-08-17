import math
a=int(input("Enter 1st military time :"))
b=int(input("Enter 2nd military time :"))
k=math.fabs(a-b)
h=k//100
s=k%(h*100)
print(h,"hours ",s,"minutes ")
