
def opPop(Arr):
    return(Arr.pop())
#main
Arr=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    x=int(input("enter the integer:"))
    Arr.append(x)
print("Your array is:",Arr)
print("The topmost integer in your stack is:",Arr[-1])
j=opPop(Arr)
print("Your popped erlement is:",j)

    
