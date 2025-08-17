#Python program for removing i-th character from a string
def RemoveiTh():
    k="y"
    while k=="y":
        str1=input("Enter a string:")
        i=int(input("Enter the index of the element you want to remove:"))
        g=str1[:i]
        h=str1[i+1:]
        print("The string after removing the element is:",g+h)
        k=input("Do you want to test the program again(y/n):")
#main
RemoveiTh()

