L=[]
n=int(input("enter the number of elements:"))
for i in range (n):
     x=int(input("enter the numbers:"))
     L.append(x)
print(L)
a=int(input("Enter the desired number to be counted: "))
def count(lists , ele):
 count_of_ele = 0
 for i in range(len(lists)):
     if L[i]==ele :
       count_of_ele += 1
 return count_of_ele
print(f"The number {a} appears in List for {count(L,a)} times !")