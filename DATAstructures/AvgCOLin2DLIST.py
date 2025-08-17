from subprocess import list2cmdline


def Input_2DList():
    r=int(input("Enter the number of rows:"))
    c=int(input("Enter the number of coloumns:"))
    L=[]
    for i in range(r):
        row=[]
        for j in range(c):
            elem=int(input("Enter element:"))
            row.append(elem)
        L.append(row)
    return r,c,L

def col_avg(r,c,L):
    for j in range(c):
        avg=0
        for i in range(r):
            avg+=L[i][j]
        avg/=r
        print("Average of coloumn",j+1,"=",avg)

rows,colc,List2D=Input_2DList()
print(List2D)
col_avg(rows,colc,List2D)
