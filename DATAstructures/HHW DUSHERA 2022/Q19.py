import csv
#Writing into a CSV file
field = ["SName","Admission number","M.P","M.C","M.M","M.E","M.Cs"]
record =[]
k="Y"
while k=="Y":
    N=input("Enter name of student:")
    A=int(input("Enter the Admission number of student:"))
    MP=int(input("Enter the Physics Marks of the student:"))
    MC=int(input("Enter the Chem Marks of the student:"))
    MM=int(input("Enter the Math Marks of the student:"))
    ME=int(input("Enter the English Marks of the student:"))
    MCs=int(input("Enter the Comp Sci Marks of the student:"))
    record.append([N,A,MP,MC,MM,ME,MCs])
    k=input("Do you want to continue yes(Y) /no(N):")

file=open("Student.csv",'w')
j=csv.writer(file)
j.writerow(field)
j.writerows(record)
file.close()
print("Records successfully added!!")
