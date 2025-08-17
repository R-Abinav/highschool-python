L = []
n=int(input("enter no of elements:"))
for i in range(n):
    x = int(input("Enter Numbers:"))
    L.append(x)
print("Enter an element to be search: ")
element = int(input())
for i in range(5):
    if element == L[i]:
        print("Element found at Index:", i)
        print("Element found at Position:", i+1)