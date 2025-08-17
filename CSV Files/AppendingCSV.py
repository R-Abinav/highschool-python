import csv
#Appending into a CSV file
record =[]
k="Y"
while k=="Y":
    N=input("Enter name of student:")
    Rn=int(input("Enter the roll number of student:"))
    C=int(input("Enter the class of the student:"))
    S=input("Enter the section of the student:")
    record.append([N,Rn,C,S])
    k=input("Do you want to continue yes(Y) /no(N):")

file=open("StudentCSV.csv",'a')
j=csv.writer(file)
j.writerows(record)
file.close()
print("Records successfully appended!!")
