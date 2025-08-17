import pickle as p
def createBin():
    f=open("emp.dat",'wb')
    eid=input("Enter the employee id:")
    ename=input("Enter name of emp:")
    desgn=input("Enter employee's designation:")
    salary=int(input("Enter the salary of employee:"))
    L=[eid,ename,desgn,salary]
    p.dump(L,f)
def display():
    f1=open("emp.dat",'rb')
    try:
        while True:
            rec=p.load(f1)
            if rec[3]>5000:
                print(rec[0],rec[1],rec[2],rec[3])
    except:
        f1.close()
#main


display()


