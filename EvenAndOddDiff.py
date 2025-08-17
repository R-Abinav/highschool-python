L=[]
n=int(input("enter the number of elements:"))
for i in range (n):
     x=int(input("enter the numbers:"))
     L.append(x)
even=[]
odd=[]
for j in L:
    if j%2==0:
        even.append(j)
    else:
        odd.append(j)
print("The original list is:",L)
print("The numbers that are even are:",even)
print("The numbers that are odd are:",odd)


          