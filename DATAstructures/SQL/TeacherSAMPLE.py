import mysql.connector as ms
c=ms.connect(host="localhost",user="root",password="Abinav@1712",database='')
if c.is_connected:
    print("Successfully connected!")
    p=c.cursor()
    s0="USE teacher;"
    p.execute(s0)
    #s1='''CREATE TABLE Emp_Det
    #(EmpId int primary key, Ename varchar(30) not null, Desgn varchar(20) not null, Salary int not null);'''
    #p.execute(s1)
    N=int(input("Enter how many teacher's details you want to insert:"))
    for i in range(N):
        EmpID=int(input(f"Enter the empID of {i+1}'s teacher:"))
        Ename=input(f"Enter the name of {i+1}'s teacher:")
        Desgn=input(f"Enter the designation of {i+1}'s teacher:")
        Salary=int(input(f"Enter the salary of {i+1}'s teacher:"))
        L=[EmpID,Ename,Desgn,Salary]
        s2='''INSERT into emp_det
        Values(%s,%s,%s,%s);'''
        p.execute(s2,L)
        c.commit()
    s3="Select * from emp_det;"
    p.execute(s3)
    RS=p.fetchall()
    for i in RS:
        print(i)
    print(type(RS))
    

else:
    print("Error while connecting!")

    