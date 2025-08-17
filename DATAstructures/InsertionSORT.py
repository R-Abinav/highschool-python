def insertionSort(A):
    for i in range(1, len(A)):
        key = A[i]
        j = i-1
        while j >=0 and key < A[j] :
                A[j+1] = A[j]
                j -= 1
        A[j+1] = key 
#main
n=8
X=[4,5,7,2,1,6,9,8]
insertionSort(X)
print(X)