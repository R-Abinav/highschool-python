file=open("PreBoard.txt",'r')
count=0
R=file.read()
word=R.split()
for i in word:
    if len(i)<4:
        count+=1
        print(i, end=", ")
    
