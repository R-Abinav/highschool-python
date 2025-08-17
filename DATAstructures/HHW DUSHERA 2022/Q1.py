def ReadList(A,n):
    for i in range(n):
        x=int(input("Enter the element:"))
        A.append(x)
    print("The list you have created is:",A)
def SumList(A,n):
    counte=0
    sume=0
    counto=0
    sumo=0
    for i in A:
        if i%2==0:
            counte+=1
            sume+=i
        else:
            counto+=1
            sumo+=i
    print("The number of even integers in your given array is :",counte)
    print("The number of odd integers in your given array is :",counto)
    print("The sum of even integers in your given array is :",sume)
    print("The sum of odd integers in your given array is :",sumo)
#main
A=[]
n=int(input("Enter the number of elements to be stored in the array:"))
ReadList(A,n)
SumList(A,n)


        
    
