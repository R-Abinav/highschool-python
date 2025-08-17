def Selectionsort(A,n):
    for i in range(n):
        Min=A[i]
        pos=i
        for j in range(i+1,n):
            if A[j]<Min:
                Min=A[j]
                pos=j
        A[pos]=A[i]
        A[i]=Min
#main
n=8
X=[4,5,7,2,1,6,9,8]
Selectionsort(X,n)
print(X)