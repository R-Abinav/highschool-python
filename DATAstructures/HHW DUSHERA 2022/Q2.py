def ReadList(A,n):
    for i in range(n):
        x=int(input("Enter the element:"))
        A.append(x)
    print("The list you have created is:",A)
def MinMax(A,n):
    min=A[0]
    max=A[0]
    for i in A:
        if i < min:
            min=i
        elif i>max:
            max=i
    
    print("The minimum integer in the array is :",min)
    print("The maximum integer in your array is :",max)
#main
A=[]
n=int(input("Enter the number of elements to be stored in the array:"))
ReadList(A,n)
MinMax(A,n)