import csv
file=open("StudentCSV.csv",'r')
g=csv.reader(file)
for i in g:
    print(i)
file.close()
print("Records have been printed on ur screen!")
