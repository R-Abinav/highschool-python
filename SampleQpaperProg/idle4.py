file=open("PreBoard.txt",'r')
R=file.read()
word=R.split()
counte=0
countt=0
counto=0
for i in R:
    for j in i:
        if j == 'e' or j == 'E':
            counte+=1
        elif j=='t' or j=='T':
            countt+=1
        elif j=='o' or j=='O':
            counto+=1
print('The number of occurances of e or E is:',counte)
print('The number of occurances of t or T is:',countt)
print('The number of occurances of t or T is:',counto)     
