def read_file():
    file=open("Story5678.txt.",'r')
    k=file.readlines()
    file.close()
    for i in k:
        print(i)
def Rev_Text():
    file=open("Story5678.txt.",'r')
    k=file.read()
    g=k.split()
    file.close()
    for i in g:
        if i[0].upper()=="I":
            print(i[::-1],end=" ")
        else:
            print(i,end=" ")
#main
print("The original contents of file:")
read_file()
print("The content of the file after reversing the words starting with 'i':")
Rev_Text()
