#Python program to print even length words in a string
str1=input("Enter a string:")
L=str1.split()
for i in L:
    if len(i)%2==0:
        print(i)

        

