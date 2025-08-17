n=int(input("Enter number of elements:"))
L=[]
for i in range(n):
    x=int(input("Enter the number:"))
    L.append(x)
count = 0
for j in L:
    count += j 
avg=count/len(L)
print("sum = ", count)
print("average = ", avg)