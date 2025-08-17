import pickle as p
def ReadBOOK():#Q17
    s=open("BOOK.dat",'rb')
    L1=p.load(s)
    s.close()
    for i in L1:
        print("||Name of book:",i[0],"||Book number of book:",i[1],"||Book price:",i[2])

def DisplayDet():
    s=open("BOOK.dat","rb")
    L1=p.load(s)
    BNo=int(input("Enter the BNo of the book you want the details :"))
    for i in L1:
        if i[2] == BNo :
            print("||Name of book:",i[0],"||Book number of book:",i[1],"||Book price:",i[2])
            
    
def CountBOOK():
    s=open("BOOK.dat","rb")
    L2=p.load(s)
    count=0
    for i in range(len(L2)):
        count+=1
    print(f"The number of books in the file is:",count)

#main
ReadBOOK()
DisplayDet()
CountBOOK()
