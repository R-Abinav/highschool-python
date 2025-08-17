#String slicing in Python to rotate a string
def Rotate():
    str1=input("Enter a string:")
    r=int(input("Enter the value to rotate the string by r elements:"))
    sL=str1[r:]+str1[:r]
    k=-r
    sR=str1[k:]+str1[:k]
    print("Left rotation:",sL)
    print("Right rotation:",sR)
#main
Rotate()
    