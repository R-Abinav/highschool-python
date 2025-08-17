#main
stack=list()
SItem={}
k='Y'
while k=='Y':
    Sname=input("Enter the name of the stationary:")
    price=int(input(f"Enter the price of {Sname}:"))
    SItem[Sname]=price
    k=input("Do you want continue (Y/N):")
print("The dictionary you have created is:",SItem)
c=0
for i in SItem.keys():
    if int(SItem[i])>75:
        stack.append(i)
        c+=1
    else:
        pass
print("The stack you have made is :",stack)
print("The number of elements in ur stack is:",c)
