#Q29_1st Sample paper
#Write a function lenFOURword(L), where L is the list of elements (list of words) passed as
#argument to the function. The function returns another list named ‘indexList’ that stores the
#indices of all four lettered word of L.
def lenFOURword(L):
    indexlist=[]
    for i in range(0,len(L)):
        if len(L[i])==4:
            indexlist.append(i)
    print(indexlist)    
#main
L=["DINESH","RAMESH","AMAN","SURESH","KARN"]
lenFOURword(L)
