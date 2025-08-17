import pickle as p 
roll=int(input('Enter a roll number to be searched:'))
flag=False
file=open("Student.dat",'rb')
List=p.load(file)
file.close()
for i in List:
    if i[1] == roll:
        flag=True
        break
if flag:
    print("The roll number to be searched has been found:",i)
else:
    print("Record not found!")

