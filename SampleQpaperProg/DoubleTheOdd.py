def DoubleTheOdd():
    
    sum=0
    for j in L:
        if j%2==0:
            pass
        else:
            sum+=j
    doublesum=2*sum
    return doublesum
#main
L=[]
n=int(input("Enter the number of elements you want in the list:"))
for i in range(n):
    x=int(input("Enter the number:"))
    L.append(x)
print(DoubleTheOdd())
