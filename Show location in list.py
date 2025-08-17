L=[]
n=int(input("enter the number of elements:"))
for i in range (n):
     x=input("enter the elements:")
     L.append(x)
a=input("Enter the element you want to search:")
b=L.index(a)
print("The index of the element in the list is:",b)
