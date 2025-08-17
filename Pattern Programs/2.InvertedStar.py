def InvertedPy(n):
    for i in range(n,0,-1):
        for j in range(0,i):
            print("*",end="")
        print("\r")
#main
n=int(input("Enter the number of rows!:"))
InvertedPy(n)
