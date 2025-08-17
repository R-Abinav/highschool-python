#Reverse words in a given String in Python
def Reverse():
    str1=input("Enter a string:")
    s=str1.split()
    k=s[::-1]
    str1=" ".join(k)
    print(str1)
#main
Reverse()