def Isempty(Stk):
    if Stk==[]:
        print("Underflow")
        return True
    else:
        return False

def Push(Stk):
    x=int(input("Enter the number of elements you want to push:"))
    for i in range(x):
        iname=input("Enter item name:")
        iprice=int(input("Enter item price:"))
        Stk.append([iname,iprice])
    print(Stk)

def Pop(Stk):
    if Isempty(Stk):
        return "Underflow"
    else:
        item=Stk.pop()
        if len(Stk)==0:
            top=None
        else:
            top=len(Stk)-1
    print(Stk)


#main
Stk=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    s=input("Enter item name:")
    i=int(input("Enter item price:"))
    Stk.append([s,i])
print("The Stack you created is:",Stk)
print("Welcome To Accessing your stack:")
print("1.Pushing into stack.")
print("2.Popping topmost element from your stack.")
k="y"
while k=="y":
    b=int(input("Enter your choice:"))
    if b==1:
        Push(Stk)
    elif b==2:
        Pop(Stk)
    k=input("Do you want to continue(y) or discontinue(n):")