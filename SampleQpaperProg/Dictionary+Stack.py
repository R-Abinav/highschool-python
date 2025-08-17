def isEmpty(Stack):
    if len(Stack)==0:
        return True
    else:
        return False
    
def opPush(Stack,element):
    Stack.append(element)

def opPop(Stack):
    if isEmpty(Stack):
        print("Underflow")
        return None
    else:
        return(Stack.pop())

def display(Stack):
    x=len(Stack)
    print("Elements in our stack are:")
    for i in range(x-1,-1,-1):
        print(Stack[i])
#main
EMP={}
n=int(input("Enter  the number of elements:"))
for i in range(n):
    k=input("Enter the key:")
    v=input("Enter the value:")
    EMP[k]=v
print("The dictionary you created is:",EMP)

Stack=list()
for j in EMP.keys():
    if int(EMP[j])<25000:
        opPush(Stack,j)
    else:
        pass

display(Stack)

    
        
        
    
