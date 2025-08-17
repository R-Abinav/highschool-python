def Factorial(n):
    if n==0:
        return 1
    c=1
    for i in range(2,n+1):
        c=c*i
    return c

def nCr(n,r):
    #formula = n!/(n-R)!r!
    k= Factorial(n)/(Factorial(n-r)*Factorial(r))
    return k

#main
n=int(input("Enter your number:"))
r=int(input("Enter ur binomial r:"))
print("nCr is :",nCr(n,r))

    