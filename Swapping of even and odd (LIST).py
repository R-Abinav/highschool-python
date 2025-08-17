L=[]
n=int(input("Enter Number of elements:"))
for i in range(n):
    x=int(input("Enter your numbers:"))
    L.append(x)
print("The original list is:",L)
for i in range(0,n,2):
    a=L[i]
    b=L[i+1]
    L[i]=b
    L[i+1]=a
print("The desired list is:",L)
    