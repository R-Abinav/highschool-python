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
#Appending
n=input("Do you want to append anything (Y/N):")
L1=[]
while n=="Y":
    N=input("Enter the name of the student:")
    R=int(input("Enter the roll no of the student:"))
    M=int(input("Enter the marks of the student:"))
    L.append([N,R,M])
    n=input("Enter Y to continue or N to discontinue:")
u=open("Student.dat",'wb')
p.dump(L1,u)
print("Record added successfully")
u.close()    
