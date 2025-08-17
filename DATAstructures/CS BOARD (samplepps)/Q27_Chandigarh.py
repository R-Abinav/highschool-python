def read_file():
    file=open("Story.txt","r")
    k=file.readlines()
    file.close()
    for i in k:
        print(i)
def count_and():
    file=open("Story.txt","r")
    g=file.read()
    L=g.split()
    count=0
    for i in L:
        if i.upper()=="AND":
            count+=1
    print("The count of the word 'and' is:",count)

#main
read_file()
count_and()
            
    
    
