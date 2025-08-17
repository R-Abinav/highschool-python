from pickle import EXT1


n=int(input("Enter number of elements:"))
L=[]
for i in range(n):
    x=input("Enter the elements:")
    L.append(x)
a = int(input("Choose the function : 1.Insert 2.Delete:"))
if a == 1:
  print(L)
  E1 = input("Enter the element you want to insert in list : ")
  I1 = int(input("Enter the index at which you would like to insert :"))
  new_L = L
  new_L.insert(I1,E1)
  print("New list is :",new_L)
elif a == 2:
  print(L)
  I2 = int(input("Enter the index you would like to delete : "))
  new_L = L
  del L[I2]
  print("New List :",new_L)

