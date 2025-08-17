#Remove all duplicates from a given string in Python
str1=input("Enter any string:")
s=str1.split()
c=0
for i in s:
    c=c+1
    for j in range(c,(len(s)-1)):
        if i==s[j]:
            p=s[j]
            s.remove(p)
str2=str(s)
print("The string after removing duplicates is:",str2)
#Not Completely working