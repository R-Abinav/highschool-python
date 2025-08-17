def read_file():
    file=open("Story1.txt","r")
    k=file.readlines()
    file.close()
    for i in k:
        print(i)

def DISPLAYWORDS():
    file=open("Story1.txt","r")
    k=file.read()
    g=k.split()
    file.close()
    count=0
    for i in g:
        if i[0].upper()=="T":
            count+=1
    print("The number of words starting with 'T' or 't' are:",count)

#main
read_file()
DISPLAYWORDS()
    
        
