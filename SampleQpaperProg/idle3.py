file=open("PreBoard.txt",'r')
R=file.readlines()
for i in R:
    if i[0] not in 'aeiou' and i[0] not in 'AEIOU':
        print(i)
    
