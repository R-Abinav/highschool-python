L1=[]
n=int(input("enter the number of elements in L1:"))
for i in range(n):
    x=int(input("Enter the numbers:"))
    L1.append(x)
print("L1:",L1)
L2=[]
m=int(input("enter the number of elements in L2:"))
for j in range(m):
    y=int(input("Enter the numbers:"))
    L2.append(y)
print("L2:",L2)
L3=[]
for a in (L1+L2):
    if a%2==0:
        L3.append(a)
    elif a%3==0:
        L3.append(a)
    else:
        continue
print("L3:",L3)
    
