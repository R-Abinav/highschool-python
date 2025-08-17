def INDEX_LIST(L):
    Index_List=[]
    for i in range(0,len(L)):
        if L[i]!=0:
            Index_List.append(i)
    print("The list containing indices of non zero values is:")
    print(Index_List)
#main
L=[]
n=int(input("Enter the number of integers you want to store:"))
for i in range(1,n+1):
    x=int(input(f"Enter your {i}st/nd/rd/th integer:"))
    L.append(x)
print("The original list you have created is :",L)
INDEX_LIST(L)
    
