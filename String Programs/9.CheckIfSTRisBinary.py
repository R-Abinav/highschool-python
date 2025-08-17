#Check if a given string is binary string or not
def BinaryORnot():
    str1=input("Enter a string:")
    c=0
    for i in str1:
        if i=="0" or i=="1":
            c+=1
        else:
            break
    if c==len(str1):
        print("The given string is a binary string!")
    else:
        print("The given string is not a binary string!")
#main
BinaryORnot()
