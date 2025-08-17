f=open("Data2.txt",'r')
k=f.read()
L=k.split()
c1=0
c2=0
c3=0
c4=0
c5=0
lvowels=['a','e','i','o','u']
uvowels=['A','E','I','O','U']
for i in k:
    if i.isalnum() == True and i.isdigit() == False:
        c1+=1
    elif i in ['a','e','i','o','u']:
        c2+=1
    elif i in ['A','E','I','O','U']:
        c3+=1
    elif i.isdigit():
        c4+=1
    else:
        c5+=1

print("Below are the counts of the stuff asked in question:")
print("Number of Alphabets present in file:",c1)
print("Number of Lowercase vowels present in file",c2)
print("Number of Uppercase vowels present in file",c3)
print("Number of digits present in file",c4)
print("Number of special characters present in file",c5)
print("End of Programme!!")
countth=0
for x in L:
    if x[-2::] == "th":
        countth+=1
print("COunt of the words ending with th is:",countth)
