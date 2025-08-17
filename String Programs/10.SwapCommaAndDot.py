#Swap commas and dots in a String
def Swap1():
    str1=input("Enter a string that contains dots and commas:")
    L=[]
    for i in str1:
        if (i=='.'):
            L.append(',')
        elif (i==','):
            L.append('.')
        elif (i==' '):
            continue
        else:
            L.append(i)
    str2=''.join(L)
    print("The string after swapping commas and dots is:",str2)
def Swap2():
    str1=input("Enter a string that contains dots and commas:")
    str2=""
    for i in str1:
        if (i=='.'):
            str2=str2+','
        elif (i==','):
            str2=str2+'.'
        elif (i==' '):
            continue
        else:
            str2=str2+i
    print("The string after swapping commas and dots is:",str2)
#main
print("Two methods of swap are available!!")
k=input("Enter the choice(1/2):")
if k==1:
    Swap1()
elif k==2:
    Swap2()
else:
    print("Invalid argument, pls read the instructions properly!")





