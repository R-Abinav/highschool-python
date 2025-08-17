r=int(input("Number of rows:"))
c=int(input("Number of coloumns:"))
A=[]
for i in range(r):
    a=[]
    for j in range(c):
        p=input("Item name:")
        q=input("Item price:")
        
        a.append(p)
    A.append(a)

print(A)