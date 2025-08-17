def Bubblesort(A,n):
    contd=1
    i=0
    while i<n-1 and contd:
        for j in range(n-1-i):
            if A[j]>A[j+1]:
                A[j],A[j+1]=A[j+1],A[j]
                contd=1
        i=i+1
    print(A)
#main
n=int(input("Enter number of elements in the array:"))
X=[]
for k in range(n):
    a=int(input("Enter the element:"))
    X.append(a)
Bubblesort(X,n)

