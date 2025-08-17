#Python program to check if a string is palindrome or not
def CheckPallindrome():
    str1=input("Enter a string:")
    k=str1[::-1]
    if k.lower()==str1.lower():
        print("It is a pallindrome!")
    else:
        print("Not a pallindrome!")
#main
CheckPallindrome()