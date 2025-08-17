def read_file():
    file=open("Story1712.txt",'r')
    k=file.readlines()
    file.close()
    for i in k:
        print(i)

def DISPLAY_WORDS():
    file=open("Story1712.txt",'r')
    k=file.read()
    g=k.split()
    file.close()
    print("The words having less than 4 letters are:")
    for i in g:
        if len(i)<4:
            print(i,end=" ")
#main
read_file()
DISPLAY_WORDS()

    
    
