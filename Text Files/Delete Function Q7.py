L=[]
n=int(input("enter the number of elements:"))
for i in range (n):
     x=int(input("enter the numbers:"))
     L.append(x)
a = int(input("Enter 1> for deleting element by index : 2> for removing by element :"))
if a==1:
    b=int(input("Enter the index:"))
    del L[b]
    print(L)
elif a==2:
    c=int(input("Enter the index:"))
    L.remove(c) 
    print(L)
    