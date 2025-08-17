import pickle as p
def search():
    r=int(input("Enter the eid you want to search:"))
    f=open("emp.dat",'rb')
    flag=False
    while True:
        try:
            rec=p.load(f)
            if rec[0]==r:
                print(rec[0])
                print(rec[1])
                print(rec[2])
                print(rec[3])
                flag=True
        except EOFError:
            break
    if flag==False:
        print("No record found!")
    f.close()

search()