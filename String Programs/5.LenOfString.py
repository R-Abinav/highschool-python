#Find length of given string 
def Count(str1):
    count=0
    for i in str1:
        count+=1
    print("Through 1st Way:",count)
def Built_in(str1):
    print("Through 2nd Way:",len(str1))
#main
str1=input("Enter a string to find its length:")
Count(str1)
Built_in(str1)

