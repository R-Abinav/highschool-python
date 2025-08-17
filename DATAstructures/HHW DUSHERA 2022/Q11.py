def Fibnocci(n):
     a=0
     b=1
     print(a,end=" , ")
     print(b,end=" , ")
     c=a+b
     while(n):
        c=a+b
        a=b
        b=c
        print(c,end=" , ")
        n=n-1
#main
n=int(input("Enter how many elements in series:"))
Fibnocci(n)