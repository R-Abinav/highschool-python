def INDEX_LIST(L):
    indexList=[]
    for i in L:
        if i != 0:
            indexList.append(L.index(i))
        else:
            pass
    return indexList

#main
L=[]
n=int(input("Enter the elements:"))
for i in range(n):
    x=int(input("Enter the number:"))
    L.append(x)
print("The original list is :",L)
L1=INDEX_LIST(L)
print(L1)
