import pickle as p
s=open("Student.dat",'rb')
L1=p.load(s)
s.close()
for i in L1:
    print("Name of student:",i[0],"Roll number of student:",i[1],"Marks of student:",i[2])
    
    
