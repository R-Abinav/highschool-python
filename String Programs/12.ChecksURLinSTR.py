#Check for URL in a String
def URLreturn1():
    str1=input("Enter any string:")
    s1=str1.split()   
    L=[]
    for i in s1:
        if i.startswith("http:") or i.startswith("https:"):
            L.append(i)
    print(L)
def URLreturn2():
    str1=input("Enter any string:")
    s1=str1.split()   
    L=[]
    for i in s1:
        if "https:" in i:
            L.append(i)
        elif "http:" in i:
            L.append(i)
    print(L)
#main
print("Which method do you want to use:")
print("1.Uses the function string.statswith")
print("2.Uses Fundamentals and no built in function!")
K=int(input("Select ur method (1/2):"))
if K==1:
    URLreturn1()
elif K==2:
    URLreturn2()
else:
    print("Invalid argument!")

