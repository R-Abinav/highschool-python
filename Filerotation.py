#Programme to rotate file
L=[]
n=int(input("Enter number of elements:"))
for i in range(n):
    x=int(input("Enter numbers:"))
    L.append(x)
print("The orginal list is:",L)
L = L[-1:] + L[:-1]
print("The rotated list is:",L)
