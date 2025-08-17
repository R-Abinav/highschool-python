import pickle as p
def ReadBOOK():#Q17
    s=open("BOOK.dat",'rb')
    L1=p.load(s)
    s.close()
    for i in L1:
        print("||Name of book:",i[0],"||Book number of book:",i[1],"||Book price:",i[2])

#main
ReadBOOK()
