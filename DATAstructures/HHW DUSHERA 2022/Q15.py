f=open("Lesson.txt",'r')
k=f.read()
L=k.split()
countthe=0
for x in L:
    if x == "The":
        countthe+=1
print("COunt of The's is:",countthe)
f.close()

g=open("Lesson.txt",'r')
b=g.readlines()
for v in range(1,len(b)):
    z=g.readline()
L1=z.split()
if L1[0] == "and":
    count+=1

print(count)
g.close()
