file=open("PreBoard.txt",'r')
count = 0
while True:
    x=file.read(1)
    if x==" ":
        count+=1
    if not x:
        break
print(count) 
file.close()
