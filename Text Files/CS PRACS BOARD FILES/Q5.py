def read_AND_display():
    f=open("story.txt",'r')
    g=f.readlines()
    for i in g:
        for j in i:
            if j[0] == "A":
                print(i)
            else:
                break
    print("End of Program")
def ChrLine():
    f=open("story.txt",'r')
    k=f.readlines()
    s=0
    c=0
    for i in k:
        c+=1
        s=len(i)
        print(f"The number of characters in line {c} is:",s-1)
#main
read_AND_display()
ChrLine()
