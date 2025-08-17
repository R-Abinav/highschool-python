X=int(input("Enter number:"))
N=int(input("Enter the number of terms:"))
sum = 1
for i in range(1,N+1):
    sum=sum*(X-i)
print("The sum of series is:",sum)
