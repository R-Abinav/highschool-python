import pickle as p
L=[]
k="Y"
while k=="Y":
    N=input("Enter the name of the student:")
    R=int(input("Enter the roll no of the student:"))
    M=int(input("Enter the marks of the student:"))
    L.append([N,R,M])
    k=input("Enter Y to continue or N to discontinue:")
file=open("Student.dat",'wb')
p.dump(L,file)
print("Record added successfully")
file.close()
#s=open("Student.dat",'rb')
#L1=p.load(s)
#s.close()
#for i in L1:
  #  print("Name of student:",i[0],"Roll number of student:",i[1],"Marks of student:",i[2])

