L=[]
n=int(input("enter the number of elements:"))
for i in range (n):
     x=int(input("enter the numbers:"))
     L.append(x)
L.sort()
print("The min number is :",L[0])
print("The max number is :",L[-1])

