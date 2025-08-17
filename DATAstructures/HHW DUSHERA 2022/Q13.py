


def StoreDet():
    file=open("Phone.txt",'w')
    n=int(input("Enter the number of friends details you want to store:"))
    for i in range(n):
        DATA=eval(input(f"Enter the name of your friend({i}):"))
        file.writelines(DATA)
    file.close()

def ReadFile():
    s=open("Phone.txt")
    k=s.read()
    l=k.split()
    for i in l:
        print(i,end="\n")
#main
StoreDet()
ReadFile()
    



