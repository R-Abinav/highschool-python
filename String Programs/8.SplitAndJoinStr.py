#Python program to split and join a string using delimiter "-"
def SplitStr(str1):
    print("Menu:")
    print("1.Using Built in function")
    print("2.Using a bigger block of code which doesnt involve built in functions")
    k=int(input("Enter the method you want to use:"))
    if k==1:
        s1=str1.split()
        print("The split string is:",s1)
    elif k==2:
        L=[]
        c=""
        for i in str1:
            if i!=" ":
                c=c+i
            elif i==" ":
                L.append(c)
                c=""
            else:
                continue
        print("The split string is:",L)

def JoinStr(str1):
    g="-"
    k=""
    for j in str1:
        if j!=" ":
            k=k+j
        elif j==" ":
            k=k+g
    print("The string after joining with delimiter looks like:",k)

#main
print("Note:ENTER A WHITESPACE IN THE END OF YOUR STRING!!")
print("Note:ENTER A WHITESPACE IN THE END OF YOUR STRING!!")
print("Note:ENTER A WHITESPACE IN THE END OF YOUR STRING!!")
str1=input("Enter a string:")
SplitStr(str1)
JoinStr(str1)


