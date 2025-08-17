#Find words which are greater than given length k
str1=input("Enter a string:")
k=int(input("Enter a length:"))
s=str1.split()
for i in s:
    if len(i)>k:
        print(i)


