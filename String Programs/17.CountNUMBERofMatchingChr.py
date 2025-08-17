#Count the Number of matching characters in a pair of string
def MatchChr():
    str1=input("Enter the 1st string:")
    str2=input("Enter the 2nd string:")
    c=0
    for i in str1:
        if i in str2:
            c+=1
    print("The total number of matching characters in both strings:",c)
#main
MatchChr()