#input 2 numbers and find the minimum according to units place
def UnitMin(a,b):
    k=a%10
    j=b%10
    if k>j :
        print(b)
    elif k<j :
        print(a)
    elif k==j:
        print("Both are equal!")    
    else:
        print("Invalid??!")
#main
a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
c=UnitMin(a,b)
print(c)
