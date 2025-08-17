def pyramid(n):
    for i in range(0, n):
        for j in range(0, i+1):
            print("*",end="")
        print("\r")
#main
n = int(input("Enter a number:"))
pyramid(n)