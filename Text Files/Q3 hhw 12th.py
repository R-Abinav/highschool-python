N=int(input("Enter a number:"))
k=2*N
sum1=0
sum2=0
if N>0:
    for i in range(N,k+1):
        sum1 = sum1+i
    print("Sum of series is:",sum1)
elif N<0:
    for j in range(k,N+1):
        sum2 = sum2+j
    print("Sum of series is:",sum2)
else:
    print("The number enetered is zero!!")
print("End of programme")
