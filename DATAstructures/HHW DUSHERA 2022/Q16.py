#Q 16 and Q 17 Done in this only
#Q17 : Read the binary file created. IN PRACTICAL WRITE 17 ANSWER AS THE def ReadBOOK() function.!!!
import pickle as p
def CreateBOOK():
    s=open("BOOK.dat",'wb')

def StoreBOOK():  
    L=[]
    N=int(input("Enter how many books you want to store:"))
    for i in range(N):
            BN=input(f"Enter the book ({i+1}) name you want to store:")
            Bno=int(input(f"Enter the book number of {BN}:"))
            BP=int(input(f"Enter the price of {BN}:"))
            L.append([BN,Bno,BP])
    file=open("BOOK.dat",'wb')
    p.dump(L,file)
    file.close()
    print("Record added successfully")

def ReadBOOK():#Q17
    s=open("BOOK.dat",'rb')
    L1=p.load(s)
    s.close()
    for i in L1:
        print("||Name of book:",i[0],"||Book number of book:",i[1],"||Book price:",i[2])

def SpecificBOOK():
    s=open("BOOK.dat","rb")
    L2=p.load(s)
    s.close()
    for j in L2:
        if j[2] >= 500:
            print(j)

#main
StoreBOOK()
ReadBOOK()
SpecificBOOK()




            





