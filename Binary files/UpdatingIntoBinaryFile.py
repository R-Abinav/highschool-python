import pickle as p 
roll=int(input('Enter a roll number to be updated:'))
flag=False
file=open("Student.dat",'rb')
List=p.load(file)
file.close()
for i in List:
    if i[1] == roll:
        flag=True
        M=int(input("Enter new marks:"))
        i[2]=M
        break
w=open("Student.dat",'wb')
p.dump(List,w)
w.close()
s=open("Student.dat",'rb')
L1=p.load(s)
s.close()
for i in L1:
    print("Name of student:",i[0],"Roll number of student:",i[1],"Marks of student:",i[2])
    
