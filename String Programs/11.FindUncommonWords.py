#Python program to find uncommon words from two Strings
def Uncommon():
    str1=input("Enter your 1st string:")
    s1=str1.split()
    str2=input("Enter your 2nd string:")
    s2=str2.split()
    L=[]
    for i in s1:
        if i not in s2:
            L.append(i)
    for j in s2:
        if j not in s1:
            L.append(j)
    print("The uncommon words are:",L)
#main
Uncommon()
